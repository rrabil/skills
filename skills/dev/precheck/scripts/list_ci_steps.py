#!/usr/bin/env python3
"""List the jobs and steps in a repo's GitHub Actions workflows.

Usage: python3 list_ci_steps.py [repo-root]

For each workflow, print its triggers, then each job in order, then each
step. Marks steps that CI lets fail, and steps that look like setup,
deploy, or secrets steps, so that an agent can make a local run list.
"""
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    sys.exit("PyYAML is not installed. Run: python3 -m pip install pyyaml")

SETUP = ("actions/checkout", "actions/setup-", "actions/cache", "actions/upload-", "actions/download-", "actions/configure-pages")
DEPLOY = ("deploy", "publish", "release", "gh-pages", "pages-artifact")


def triggers(wf):
    on = wf.get("on", wf.get(True))  # YAML reads a bare `on` key as True
    if isinstance(on, str):
        return [on]
    if isinstance(on, list):
        return on
    if isinstance(on, dict):
        return list(on)
    return []


def job_order(jobs):
    done, order = set(), []
    while len(order) < len(jobs):
        progress = False
        for name, job in jobs.items():
            if name in done:
                continue
            needs = job.get("needs", [])
            needs = [needs] if isinstance(needs, str) else needs
            if all(n in done for n in needs):
                order.append(name)
                done.add(name)
                progress = True
        if not progress:
            order += [n for n in jobs if n not in done]
            break
    return order


def tags(step, job):
    out = []
    uses = step.get("uses", "")
    label = f"{step.get('name', '')} {uses}".lower()
    if uses.startswith(SETUP):
        out.append("setup")
    if any(word in label for word in DEPLOY):
        out.append("deploy?")
    if "secrets." in str(step):
        out.append("secrets")
    if step.get("continue-on-error") or job.get("continue-on-error"):
        out.append("not-blocking")
    if str(step.get("with", {}).get("fail", "")).lower() == "false":
        out.append("not-blocking")
    return out


def main():
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
    files = sorted((root / ".github" / "workflows").glob("*.y*ml"))
    if not files:
        sys.exit(f"No GitHub Actions workflows in {root / '.github' / 'workflows'}")
    for path in files:
        wf = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        print(f"== {path.name}  (on: {', '.join(map(str, triggers(wf)))})")
        jobs = wf.get("jobs", {}) or {}
        for name in job_order(jobs):
            job = jobs[name]
            wd = (job.get("defaults", {}) or {}).get("run", {}).get("working-directory")
            extra = []
            if wd:
                extra.append(f"working-directory: {wd}")
            if job.get("if"):
                extra.append(f"if: {job['if']}")
            if any(word in name.lower() for word in DEPLOY):
                extra.append("deploy?")
            print(f"  job {name}" + (f"  ({'; '.join(extra)})" if extra else ""))
            for i, step in enumerate(job.get("steps", []) or [], 1):
                label = step.get("name") or step.get("uses") or "run"
                t = tags(step, job)
                print(f"    {i}. {label}" + (f"  [{', '.join(t)}]" if t else ""))
                if "uses" in step:
                    print(f"       uses: {step['uses']}")
                    if step.get("with"):
                        print(f"       with: {step['with']}")
                if "run" in step:
                    for line in str(step["run"]).strip().splitlines():
                        print(f"       $ {line}")
                if step.get("working-directory"):
                    print(f"       (working-directory: {step['working-directory']})")


if __name__ == "__main__":
    main()
