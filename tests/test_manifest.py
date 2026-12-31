import hashlib
from pathlib import Path

import numpy as np
from safetensors.numpy import save_file

from antibadmm.manifest import describe_weights


def test_describe_weights(tmp_path: Path) -> None:
    path = tmp_path / "model.safetensors"
    save_file({"w": np.zeros((2, 3), dtype=np.float32)}, path)

    record = describe_weights(path)

    assert record["sha256"] == hashlib.sha256(path.read_bytes()).hexdigest()
    assert record["tensors"] == {"w": {"shape": [2, 3], "dtype": "F32"}}
    assert record["source_commit"] is None
