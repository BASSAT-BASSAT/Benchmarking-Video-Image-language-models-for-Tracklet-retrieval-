#!/usr/bin/env bash
# Pin a WSL2 Ubuntu env for PE family quantization (ModelOpt + TensorRT).
# Run inside WSL2, not PowerShell. Does not touch the Windows crowd-gpu env.
#
# Usage:
#   bash scripts/setup_modelopt_wsl.sh
#   bash scripts/setup_modelopt_wsl.sh --report-only
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
VENV="${SHAWAF_OPTIM_VENV:-$HOME/.venvs/shawaf-optim}"
REPORT_DIR="${SHAWAF_OPTIM_REPORT:-$ROOT/results/optimization}"
REPORT_ONLY=0

for arg in "$@"; do
  case "$arg" in
    --report-only) REPORT_ONLY=1 ;;
    -h|--help)
      sed -n '1,12p' "$0"
      exit 0
      ;;
  esac
done

need_cmd() {
  command -v "$1" >/dev/null 2>&1 || {
    echo "missing required command: $1" >&2
    exit 1
  }
}

write_env_report() {
  mkdir -p "$REPORT_DIR"
  local out="$REPORT_DIR/env_report.json"
  python3 - <<'PY' "$out" "$VENV"
import json, os, platform, shutil, subprocess, sys
from datetime import datetime, timezone
from pathlib import Path

out, venv = Path(sys.argv[1]), Path(sys.argv[2])

def run(cmd):
    try:
        return subprocess.check_output(cmd, text=True, stderr=subprocess.STDOUT).strip()
    except Exception as exc:  # noqa: BLE001
        return f"ERROR: {exc}"

def pip_show(pkg):
    py = venv / "bin" / "python"
    if not py.exists():
        return None
    try:
        text = subprocess.check_output([str(py), "-m", "pip", "show", pkg], text=True, stderr=subprocess.DEVNULL)
    except Exception:
        return None
    for line in text.splitlines():
        if line.startswith("Version:"):
            return line.split(":", 1)[1].strip()
    return None

smi = run(["nvidia-smi", "--query-gpu=name,driver_version,memory.total", "--format=csv,noheader"])
report = {
    "generated_at": datetime.now(timezone.utc).isoformat(),
    "platform": platform.platform(),
    "uname": platform.uname()._asdict(),
    "python": sys.version,
    "venv": str(venv),
    "nvidia_smi_gpu": smi,
    "nvcc": run(["nvcc", "--version"]) if shutil.which("nvcc") else None,
    "trtexec": run(["trtexec", "--version"]) if shutil.which("trtexec") else (
        run(["/usr/src/tensorrt/bin/trtexec", "--version"]) if Path("/usr/src/tensorrt/bin/trtexec").exists() else None
    ),
    "packages": {
        "nvidia-modelopt": pip_show("nvidia-modelopt"),
        "onnx": pip_show("onnx"),
        "onnxruntime-gpu": pip_show("onnxruntime-gpu") or pip_show("onnxruntime"),
        "tensorrt": pip_show("tensorrt"),
        "torch": pip_show("torch"),
        "nvidia-ml-py": pip_show("nvidia-ml-py"),
    },
    "notes": (
        "Paper path is WSL2 Ubuntu + matching TensorRT system libs. "
        "Windows ModelOpt/TensorRT is not the reproducibility path."
    ),
}
out.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
print(f"wrote {out}")
PY
}

if [[ "$REPORT_ONLY" -eq 1 ]]; then
  write_env_report
  exit 0
fi

need_cmd python3
need_cmd nvidia-smi

echo "==> creating venv at $VENV"
python3 -m venv "$VENV"
# shellcheck disable=SC1091
source "$VENV/bin/activate"
python -m pip install -U pip wheel setuptools

echo "==> installing requirements-optim.txt (CPU/metadata packages + ModelOpt)"
python -m pip install -r "$ROOT/requirements-optim.txt"

# Torch CUDA wheel is environment-specific; install a CUDA 12.x build if missing.
if ! python -c "import torch" 2>/dev/null; then
  echo "==> installing torch (CUDA 12.4 index; adjust if needed)"
  python -m pip install --index-url https://download.pytorch.org/whl/cu124 \
    "torch>=2.4,<2.7" "torchvision>=0.19,<0.22"
fi

echo "==> TensorRT note"
if command -v trtexec >/dev/null 2>&1 || [[ -x /usr/src/tensorrt/bin/trtexec ]]; then
  echo "trtexec found"
else
  cat <<'EOF'
TensorRT system package / trtexec not found.
Install TensorRT 10.x for your CUDA version from NVIDIA, then:
  export PATH=/usr/src/tensorrt/bin:$PATH
  export LD_LIBRARY_PATH=/usr/src/tensorrt/lib:${LD_LIBRARY_PATH:-}
  pip install /path/to/matching/tensorrt-*-cp*.whl
EOF
fi

write_env_report
echo "==> done. Activate with: source $VENV/bin/activate"
echo "Before CUDA jobs: python -m shawaf_vlm.optim.gpu_guard --wait"
