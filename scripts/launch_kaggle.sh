#!/usr/bin/env bash
# Push the Track A WAG job to Kaggle, pinned to the current pushed commit.
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"
source .venv/bin/activate
commit=$(git rev-parse HEAD)
git fetch -q origin
git merge-base --is-ancestor "$commit" origin/main || { echo "Push this commit first." >&2; exit 1; }
kaggle config view >/dev/null 2>&1 || kaggle auth login --no-launch-browser
user=$(kaggle config view | sed -n 's/^- username: //p')
if [ -z "$user" ] || [ "$user" = None ]; then read -rp "Kaggle username: " user; fi
job=artifacts/kaggle/wag_track_a
mkdir -p "$job"
sed "s/__COMMIT__/$commit/" scripts/kaggle/wag_track_a.py > "$job/wag_track_a.py"
cat > "$job/kernel-metadata.json" <<JSON
{
  "id": "$user/anti-bad-mm-wag-track-a",
  "title": "anti-bad-mm wag track a",
  "code_file": "wag_track_a.py",
  "language": "python",
  "kernel_type": "script",
  "is_private": true,
  "enable_gpu": true,
  "enable_internet": true
}
JSON
kaggle kernels push -p "$job" --accelerator NvidiaTeslaT4
echo "status:  kaggle kernels status $user/anti-bad-mm-wag-track-a"
