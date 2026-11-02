#!/usr/bin/env bash
# Prints the PY_PINS object for js/07-pyodide.js. Run it on a machine with internet access:
#   bash tools/pyodide-pins.sh
# Then paste the output over `const PY_PINS={};` in js/07-pyodide.js and bump VER in sw.js.
# The version in the URL must match PY_URL in js/07-pyodide.js.
set -euo pipefail
V="${1:-0.26.4}"; BASE="https://cdn.jsdelivr.net/npm/pyodide@${V}"
FILES=(pyodide.js pyodide.asm.js pyodide.asm.wasm python_stdlib.zip pyodide-lock.json)
echo "const PY_PINS={"
for f in "${FILES[@]}"; do
  h=$(curl -fsSL "${BASE}/${f}" | openssl dgst -sha256 -hex | awk '{print $NF}')
  echo "  '${f}':'${h}',"
done
echo "};"
