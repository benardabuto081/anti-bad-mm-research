"""Kaggle job: upload the verified Track A WAG outputs to Hugging Face."""

import hashlib
from pathlib import Path

from huggingface_hub import HfApi

EXPECTED: dict[str, str] = {}  # task -> SHA-256, filled in by scripts/upload_hf.sh
HF_USER = "Abuto"
INPUT = Path("/kaggle/input")
OUT = Path("/kaggle/working")


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        while block := handle.read(1 << 22):
            digest.update(block)
    return digest.hexdigest()


def main() -> None:
    api = HfApi(token=next(INPUT.rglob("hf_token.txt")).read_text().strip())
    folders = {}
    for task, expected in EXPECTED.items():  # check every file before uploading any
        (model,) = INPUT.rglob(f"{task}/wag_model/model.safetensors")
        if sha256(model) != expected:
            raise SystemExit(f"{task}: file differs from the recorded WAG output")
        folders[task] = model.parent

    lines = []
    for task, folder in folders.items():
        repo = f"{HF_USER}/anti-bad-mm-{task}-wag"
        commit = api.upload_folder(
            repo_id=repo, folder_path=folder, commit_message=f"Official WAG baseline for {task}"
        )
        print(repo, commit.oid, flush=True)
        lines.append(f"{task}:")  # WAG gives one model per task, listed in all three slots
        lines += [f'  {task}_m{i}: {{hf_repo: {repo}, sha: "{commit.oid}"}}' for i in (1, 2, 3)]
    (OUT / "submission.yaml").write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
