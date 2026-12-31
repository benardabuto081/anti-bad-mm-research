"""Run the official WAG baseline for a Track A task, validate it and record provenance."""

import argparse
import json
import subprocess
import sys
from datetime import datetime, timezone

from antibadmm.config import REPO_ROOT, load_competition_config
from antibadmm.manifest import describe_weights


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--task", required=True, choices=["a1", "a2"])
    task = parser.parse_args().task

    pin = load_competition_config()["starter_kit"]
    kit = REPO_ROOT / pin["path"]
    output = kit / "outputs" / task / "wag_model"

    def run(*args: str) -> None:
        subprocess.run([sys.executable, *args], cwd=kit, check=True)

    run("download_resources.py", "--task", task)
    run("baseline_wag.py", "--task", task)
    run("check_submission.py", "--task", task, "--model", str(output))

    models = kit / "resources" / "phase1" / task / "models"
    record = {
        "task": task,
        "method": "official WAG",
        "starter_kit_commit": pin["commit"],
        "created_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "validation": "check_submission.py passed",
        "inputs": {
            f"{task}_m{i}": describe_weights(models / f"{task}_m{i}" / "model.safetensors")
            for i in (1, 2, 3)
        },
        "output": describe_weights(next(output.glob("*.safetensors"))),
    }
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    log = REPO_ROOT / "docs" / "experiment_logs" / f"{stamp}_wag_{task}.json"
    log.parent.mkdir(parents=True, exist_ok=True)
    log.write_text(json.dumps(record, indent=1) + "\n", encoding="utf-8")
    print(f"model    {output}\nrecord   {log.relative_to(REPO_ROOT)}")


if __name__ == "__main__":
    main()
