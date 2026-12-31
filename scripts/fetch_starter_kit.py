"""Clone the official starter kit and check out the pinned commit."""

import subprocess

from antibadmm.config import REPO_ROOT, load_competition_config


def main() -> None:
    kit = load_competition_config()["starter_kit"]
    target = REPO_ROOT / kit["path"]
    if not target.exists():
        subprocess.run(["git", "clone", kit["repo"], str(target)], check=True)
    git = ["git", "-C", str(target)]
    subprocess.run([*git, "fetch", "--quiet", "origin"], check=True)
    subprocess.run([*git, "checkout", "--quiet", kit["commit"]], check=True)
    newer = subprocess.run(
        [*git, "rev-list", "--count", f"{kit['commit']}..origin/HEAD"],
        check=True, capture_output=True, text=True,
    ).stdout.strip()
    print(f"starter kit at {kit['commit'][:7]}; upstream commits newer than pin: {newer}")


if __name__ == "__main__":
    main()
