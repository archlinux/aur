# Run from a scratch directory outside the unpacked source tree.
set -eu
source_dir=$1
python -m venv --without-pip --system-site-packages venv
venv/bin/python -m installer --overwrite-existing "$source_dir"/dist/*.whl

python_bin=$PWD/venv/bin/python
"$python_bin" -I - <<'PYTHON'
import sys
from pathlib import Path

import kara_templater

assert Path(kara_templater.__file__).resolve().is_relative_to(sys.prefix)
wasm_dir = kara_templater.wasm_assets_dir()
assert (wasm_dir / "kara_core.wasm").stat().st_size > 0
assert (wasm_dir / "wrapper.mjs").stat().st_size > 0
PYTHON

# Run the /proc/self/maps check in a clean process so optional host fontTools
# helpers (e.g. python-uharfbuzz) loaded by other tests cannot pollute it.
PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 "$python_bin" -I -m pytest -q -p no:cacheprovider \
  "$source_dir/tests/test_fonts.py" -k test_linux_process_loads_zero_c_font_libraries
# Expose test fixtures and preview helpers while keeping the wheel as the library under test.
ln -s "$source_dir/tools" "$source_dir/examples" "$source_dir/tests" .
PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 "$python_bin" -I -m pytest -q -p no:cacheprovider \
  -o "pythonpath=$PWD" "$source_dir/tests" -k "not test_linux_process_loads_zero_c_font_libraries"

venv/bin/kara-templater "$source_dir/examples/karaoke.ass" output.hook
grep -q '^//!HOOK MAIN' output.hook
venv/bin/python -I - <<'PY'
from pathlib import Path
from kara_templater import Scene, TextDraw, Vec2

scene = Scene(width=96, height=64, fps=10.0)
scene.add(TextDraw(text="A", start=0.0, end=1.0, position=Vec2(48.0, 32.0)))
path = Path("lyric.hook")
scene.export(path)
assert "//!HOOK MAIN" in path.read_text()
PY
