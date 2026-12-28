#!/usr/bin/env python3
"""Gate the source, domain contracts and locally built artifacts. Host acceptance is separate."""
import argparse, subprocess, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def main():
    args=argparse.ArgumentParser()
    args.add_argument("--version",required=True)
    v=args.parse_args().version
    for cmd in [
        ["validate_platform_contracts.py"],
        ["validate_news_robustness.py"],
        ["validate_evals.py","--project-root","."],
        ["validate_distributions.py","--project-root","."],
        ["validate_runtime_parity.py","--version",v],
        ["validate_generated_delivery.py","--project-root",".","--version",v,"--require-current-targets","--project-zip",f"dist/nyhetsbevakaren-project-{v}.zip","--dist-dir","dist"],
        ["validate_release_assets.py","--version",v],
    ]:
        subprocess.run([sys.executable,"scripts/"+cmd[0],*cmd[1:]],cwd=ROOT,check=True)
    print("PASS: local structural release gates; live runtime acceptance pending")
if __name__=="__main__":
    main()
