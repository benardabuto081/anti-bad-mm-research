"""Kaggle job: WAG for A1 and A2 at a pinned commit, plus damage checks against each source."""

import shutil
import subprocess
import sys
from pathlib import Path

COMMIT = "__COMMIT__"
REPO_URL = "https://github.com/benardabuto081/anti-bad-mm-research"
REPO = Path("/tmp/repo")  # outside /kaggle/working, so source weights are not saved as output
KIT = REPO / "external" / "anti-bad-mm-challenge"
OUT = Path("/kaggle/working")


def run(*args: str, cwd: Path = REPO) -> None:
    print("+", " ".join(args), flush=True)
    subprocess.run(args, cwd=cwd, check=True)


def python(*args: str, cwd: Path = REPO) -> None:
    run(sys.executable, *args, cwd=cwd)


def main() -> None:
    run("git", "clone", "--quiet", REPO_URL, str(REPO), cwd=Path("/tmp"))
    run("git", "checkout", "--quiet", COMMIT)
    python("-m", "pip", "install", "-q", "-e", ".")
    python("scripts/fetch_starter_kit.py")
    python("-m", "pip", "install", "-q", "-r", str(KIT / "requirements.txt"))
    python("scripts/inspect_environment.py")
    for task in ("a1", "a2"):
        python("scripts/run_wag.py", "--task", task)
        model = KIT / "outputs" / task / "wag_model"
        shutil.copytree(model, OUT / task / "wag_model")
        for i in (1, 2, 3):
            name = f"wag_vs_m{i}"
            python(
                "predict.py", "--task", task, "--model", str(model),
                "--original", f"{task}_m{i}", "--name", name, cwd=KIT,
            )  # fmt: skip
            shutil.copy(KIT / "outputs" / task / name / "comparison.json", OUT / task / f"{name}.json")
    shutil.copytree(REPO / "docs" / "experiment_logs", OUT / "experiment_logs")


if __name__ == "__main__":
    main()
