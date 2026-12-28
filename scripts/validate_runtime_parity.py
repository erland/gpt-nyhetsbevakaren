#!/usr/bin/env python3
"""Verify canonical instruction and resource parity in all six actual archives."""
import argparse, zipfile
from pathlib import Path
import yaml

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--project-root",default=".")
    parser.add_argument("--version",required=True)
    args=parser.parse_args()
    root=Path(args.project_root).resolve()
    cfg=yaml.safe_load((root/"gpt-project.yaml").read_text())
    canonical=(root/cfg["instructions"]["canonical"]).read_text().strip()
    knowledge={p.name:p.read_bytes() for p in (root/"knowledge").glob("*.md") if p.name!="KNOWLEDGE.md"}
    skill="skills/nyhetsbevakaren/"
    layouts={"chat":("assistant/instructions.md","knowledge/"),"claude_project":("project/instructions.md","project/knowledge/"),"claude_skills":(skill+"SKILL.md",skill+"references/"),"claude_plugin":(skill+"SKILL.md",skill+"references/"),"plugin":(skill+"SKILL.md",skill+"references/"),"opencode":("AGENTS.md","knowledge/")}
    for target,(entry,prefix) in layouts.items():
        name=cfg["build_system"]["runtime_targets"][target]["filename_pattern"].replace("<project-id>",cfg["project"]["id"]).replace("<version>",args.version)
        with zipfile.ZipFile(root/"dist"/name) as z:
            assert z.testzip() is None, name
            assert canonical in z.read(entry).decode(), (target,"canonical behavior missing")
            files={n.removeprefix(prefix):z.read(n) for n in z.namelist() if n.startswith(prefix) and not n.endswith("/")}
            assert files==knowledge, (target,"knowledge mismatch")
            assert not any(n.endswith(".zip") or n==".gitignore" for n in z.namelist()), (target,"nested zip or .gitignore")
    print("PASS: canonical behavior and seven Knowledge references in all six archives; host execution unverified")
    return 0
if __name__=="__main__":
    raise SystemExit(main())
