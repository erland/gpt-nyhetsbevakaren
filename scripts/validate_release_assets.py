#!/usr/bin/env python3
"""Check exact release asset paths from canonical targets and verify manifest hashes."""
import argparse, hashlib, json
from pathlib import Path
import yaml
ROOT=Path(__file__).resolve().parents[1]
def main():
    p=argparse.ArgumentParser()
    p.add_argument("--version",required=True)
    p.add_argument("--dist",type=Path,default=ROOT/"dist")
    p.add_argument("--print-paths",action="store_true")
    args=p.parse_args()
    cfg=yaml.safe_load((ROOT/"gpt-project.yaml").read_text())
    project=cfg["project"]["id"]
    names={f"{project}-project-{args.version}.zip"}
    names.update(t["filename_pattern"].replace("<project-id>",project).replace("<version>",args.version) for t in cfg["build_system"]["runtime_targets"].values())
    names.add("SHA256SUMS.txt")
    manifest=json.loads((args.dist/"DELIVERY-MANIFEST.json").read_text())
    assert manifest["version"]==args.version
    entries={x["file"]:x for x in manifest["artifacts"]}
    assert len(entries)==len(manifest["artifacts"])
    assert names==set(entries)
    assert {p.name for p in args.dist.iterdir() if p.is_file()}==names|{"DELIVERY-MANIFEST.json"}
    for f,x in entries.items():
        data=(args.dist/f).read_bytes()
        assert len(data)==x["size"] and hashlib.sha256(data).hexdigest()==x["sha256"], f
    if args.print_paths:
        print("\n".join(str(args.dist/f) for f in sorted(names|{"DELIVERY-MANIFEST.json"})))
    else:
        print("PASS: seven ZIPs and two metadata files")
    return 0
if __name__=="__main__":
    raise SystemExit(main())
