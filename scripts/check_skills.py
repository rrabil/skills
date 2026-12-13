"""Check every skill in skills/<plugin>/<skill>/ against the rules in AGENTS.md.

Usage:
  python3 scripts/check_skills.py              check the skills
  python3 scripts/check_skills.py --base REF   also check versions and the changelog
                                               against a git ref, such as origin/main
Exit code 0 means all checks pass.
"""
import argparse
import json
import pathlib
import re
import subprocess
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
MARKETPLACE = ROOT / ".claude-plugin" / "marketplace.json"
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
TEXT_SUFFIXES = {".md", ".txt", ".py", ".js", ".mjs", ".sh", ".json", ".yml", ".yaml", ".toml"}
# Paths outside the skill folder, or on one person's computer.
OUTSIDE_PATH_RE = re.compile(r"\.\./|[A-Za-z]:\\\\?Users|/Users/|/home/[a-z]")
# Tool names of one agent, such as "the Read tool" or "Skill tool".
AGENT_TOOL_RE = re.compile(r"\b(Read|Write|Edit|Bash|Grep|Glob|Skill|Task|WebFetch|WebSearch|TodoWrite) tool\b")

errors = []


def fail(path, message):
    errors.append(f"{path.relative_to(ROOT)}: {message}")


def frontmatter(path):
    text = path.read_text(encoding="utf-8")
    match = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not match:
        fail(path, "no YAML frontmatter between two '---' lines")
        return None
    try:
        data = yaml.safe_load(match.group(1))
    except yaml.YAMLError as err:
        fail(path, f"frontmatter is not valid YAML: {err}")
        return None
    return data if isinstance(data, dict) else {}


def check_skills(plugins):
    names = {}
    for plugin in sorted(p for p in SKILLS.iterdir() if p.is_dir()):
        if plugin.name not in plugins:
            fail(plugin, "this plugin folder is not in .claude-plugin/marketplace.json")
        for skill in sorted(s for s in plugin.iterdir() if s.is_dir()):
            skill_md = skill / "SKILL.md"
            if not skill_md.is_file():
                fail(skill, "no SKILL.md file")
                continue
            data = frontmatter(skill_md)
            if data is None:
                continue
            name = data.get("name")
            if not name:
                fail(skill_md, "frontmatter has no 'name'")
            elif name != skill.name:
                fail(skill_md, f"'name' is '{name}', but the folder is '{skill.name}'")
            elif not NAME_RE.match(name) or len(name) > 64:
                fail(skill_md, f"'name' must be lowercase words with hyphens, 64 characters or less: '{name}'")
            if name in names:
                fail(skill_md, f"'{name}' is also the name of {names[name]}")
            names[name] = skill.relative_to(ROOT)
            description = data.get("description")
            if not description or not str(description).strip():
                fail(skill_md, "frontmatter has no 'description'")
            elif len(str(description)) > 1024:
                fail(skill_md, "'description' is longer than 1024 characters")
            if not isinstance(data.get("sources"), list):
                fail(skill_md, "frontmatter needs 'sources' as a list (use 'sources: []' if there are none)")
            for file in skill.rglob("*"):
                if not file.is_file() or file.suffix not in TEXT_SUFFIXES:
                    continue
                text = file.read_text(encoding="utf-8", errors="replace")
                for number, line in enumerate(text.splitlines(), 1):
                    if OUTSIDE_PATH_RE.search(line):
                        fail(file, f"line {number} refers to a path outside the skill folder")
                    if AGENT_TOOL_RE.search(line):
                        fail(file, f"line {number} names the tool of one agent; write the step as a plain action")


def git(*args):
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, check=True).stdout


def check_versions(base, plugins):
    changed = git("diff", "--name-only", f"{base}...HEAD").splitlines()
    try:
        old = json.loads(git("show", f"{base}:.claude-plugin/marketplace.json"))
        old_versions = {p["name"]: p.get("version") for p in old.get("plugins", [])}
    except subprocess.CalledProcessError:
        old_versions = {}
    changelog_changed = "CHANGELOG.md" in changed
    for name, version in plugins.items():
        if not any(path.startswith(f"skills/{name}/") for path in changed):
            continue
        if old_versions.get(name) == version:
            fail(MARKETPLACE, f"skills/{name}/ changed, so increase the '{name}' version (now {version})")
        if not changelog_changed:
            fail(ROOT / "CHANGELOG.md", f"skills/{name}/ changed, so add a changelog entry")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--base", help="git ref to compare with, such as origin/main")
    args = parser.parse_args()
    market = json.loads(MARKETPLACE.read_text(encoding="utf-8"))
    plugins = {p["name"]: p.get("version") for p in market.get("plugins", [])}
    for name, version in plugins.items():
        if not version or not re.match(r"^\d+\.\d+\.\d+$", version):
            fail(MARKETPLACE, f"plugin '{name}' needs a version in the form MAJOR.MINOR.PATCH")
    check_skills(plugins)
    if args.base:
        check_versions(args.base, plugins)
    for error in errors:
        print(f"FAIL {error}")
    count = sum(1 for p in SKILLS.glob("*/*/SKILL.md"))
    print(f"{count} skills checked, {len(errors)} problems")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
