#!/usr/bin/env bash
# Upload Track A WAG outputs from Kaggle to Hugging Face, then build the submission zip.
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"
source .venv/bin/activate
user=$(kaggle config view | sed -n 's/^- username: //p')
secret="$user/anti-bad-mm-upload-token"
kernel="$user/anti-bad-mm-upload-track-a"
job=artifacts/kaggle/upload_track_a
mkdir -p "$job"

python - "$job/upload_track_a.py" <<'PY'
import glob, json, sys
from pathlib import Path

expected = {}
for task in ("a1", "a2"):
    record = sorted(glob.glob(f"docs/experiment_logs/*_wag_{task}.json"))[-1]
    expected[task] = json.loads(Path(record).read_text())["output"]["sha256"]
template = Path("scripts/kaggle/upload_track_a.py").read_text()
marker = "EXPECTED: dict[str, str] = {}"
assert template.count(marker) == 1
Path(sys.argv[1]).write_text(template.replace(marker, f"EXPECTED = {json.dumps(expected)}"))
PY
cat > "$job/kernel-metadata.json" <<JSON
{
  "id": "$kernel",
  "title": "anti-bad-mm upload track a",
  "code_file": "upload_track_a.py",
  "language": "python",
  "kernel_type": "script",
  "is_private": true,
  "enable_internet": true,
  "dataset_sources": ["$secret"],
  "kernel_sources": ["$user/anti-bad-mm-wag-track-a"]
}
JSON

read -rsp "Hugging Face token (input hidden): " token; echo
[[ $token == hf_* ]] || { echo "That does not look like a Hugging Face token." >&2; exit 1; }
tmp=$(mktemp -d)
cleanup() {
  rm -rf "$tmp"
  kaggle datasets delete -y "$secret" ||
    echo "WARNING: delete $secret on kaggle.com yourself, and revoke the token now." >&2
}
trap cleanup EXIT
printf '%s' "$token" > "$tmp/hf_token.txt"
unset token
printf '{"id": "%s", "title": "anti-bad-mm upload token", "licenses": [{"name": "other"}]}\n' \
  "$secret" > "$tmp/dataset-metadata.json"
kaggle datasets create -p "$tmp" -q
for _ in $(seq 30); do
  state=$(kaggle datasets status "$secret" 2>&1 || true)
  [[ $state == *ready* ]] && break
  sleep 10
done
[[ $state == *ready* ]] || { echo "Token dataset not ready: $state" >&2; exit 1; }

kaggle kernels push -p "$job"
sleep 30
while s=$(kaggle kernels status "$kernel" 2>&1); echo "$(date +%T) $s"; [[ $s =~ QUEUED|RUNNING ]]; do
  sleep 60
done
kaggle kernels logs "$kernel" > "$job/run.log" 2>&1 || true
[[ $s == *COMPLETE* ]] || { tail -c 3000 "$job/run.log"; exit 1; }
kaggle kernels output "$kernel" -p "$job/out" --file-pattern 'submission\.yaml$' -o -q

cp "$job/out/submission.yaml" submission.yaml
cat submission.yaml
(cd external/anti-bad-mm-challenge &&
  python create_submission.py --submission ../../submission.yaml \
    --out ../../artifacts/submission_track_a.zip)
git add submission.yaml
git diff --cached --quiet || git commit -q -m "chore: record Track A WAG submission commits"
git push -q origin main
echo "Zip ready: artifacts/submission_track_a.zip"
