# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=python-widgetsnbextension
pkgver=4.0.16
pkgrel=1
pkgdesc="Interactive widgets for the classic Jupyter Notebook interface"
arch=('any')
url="https://github.com/jupyter-widgets/ipywidgets"
license=('BSD-3-Clause')
depends=(python )
makedepends=(python-build python-installer python-wheel python-setuptools python-jupyter-packaging nodejs npm corepack)
_commit=8ada3542abe85fdc52e2bfeeecc07f8db351cb9c
source=("$pkgname-$_commit.tar.gz::$url/archive/$_commit.tar.gz")
sha256sums=('dee8b01022c1c9e7fb42762c493245e36f66fb852cee9eb7b44b47334238810d')

build() {
  cd "ipywidgets-$_commit"
  export YARN_ENABLE_TELEMETRY=0 NX_DAEMON=false
  # Only Yarn's built-in TypeScript compatibility patch differs. Preserve all
  # dependency versions, registry checksums and the original lockfile.
  cp yarn.lock "$srcdir/upstream.lock"
  corepack yarn@3.8.7 install --mode=update-lockfile
  python - "$srcdir/upstream.lock" <<'PYTHON'
from pathlib import Path
import sys, difflib, re
old=Path(sys.argv[1]).read_text().splitlines()
new=Path("yarn.lock").read_text().splitlines()
changes=[l[2:].strip() for l in difflib.ndiff(old,new) if l.startswith(("+ ","- "))]
assert len(changes) in (3,4),changes[:10]
assert all("typescript@patch:typescript@npm%3A6.0.3#~builtin<compat/typescript>::version=6.0.3&hash=" in line or re.fullmatch("checksum: [a-f0-9]{128}",line) for line in changes)
assert sum("resolution:" in line for line in changes)==2
PYTHON
  corepack yarn@3.8.7 install --immutable
  # Node 26 interprets the extensionless CommonJS entry point as ESM.
  python - <<'PYTHON'
from pathlib import Path
import json
for manifest in Path("node_modules").rglob("yargs/package.json"):
    entry=manifest.with_name("yargs")
    if not entry.is_file() or "require('./build/index.cjs')" not in entry.read_text():
        continue
    dest=entry.with_suffix(".cjs")
    dest.write_bytes(entry.read_bytes())
    text=manifest.read_text().replace('"./yargs"', '"./yargs.cjs"')
    data=json.loads(text)
    exports=data.get("exports",{})
    if "./yargs.cjs" in exports:
        exports["./yargs"]=exports.pop("./yargs.cjs")
    manifest.write_text(json.dumps(data))
PYTHON
  corepack yarn@3.8.7 exec tsc --build packages/base packages/controls packages/output packages/base-manager packages/html-manager
  corepack yarn@3.8.7 workspace @jupyter-widgets/controls run build:css
  corepack yarn@3.8.7 workspace @jupyter-widgets/notebook-manager run build
  cd "$srcdir"
  cd "ipywidgets-8ada3542abe85fdc52e2bfeeecc07f8db351cb9c/python/widgetsnbextension"
  python -m build --wheel --no-isolation
}

check() {
  local site="$srcdir/check/usr/lib/python$(python -c 'import sys; print("%d.%d" % sys.version_info[:2])')/site-packages"
  python -m installer --destdir="$srcdir/check" "ipywidgets-8ada3542abe85fdc52e2bfeeecc07f8db351cb9c/python/widgetsnbextension"/dist/*.whl
  export PYTHONPATH="$site"
  python -P - <<'PY'
from widgetsnbextension import _jupyter_nbextension_paths
from pathlib import Path
import json, widgetsnbextension
spec=_jupyter_nbextension_paths()[0]
assert spec['require']=='jupyter-js-widgets/extension'
root=Path(widgetsnbextension.__file__).resolve().parents[4]
asset=root/'share/jupyter/nbextensions/jupyter-js-widgets/extension.js'
assert asset.stat().st_size>100000 and 'define(' in asset.read_text()
config=root/'etc/jupyter/nbconfig/notebook.d/widgetsnbextension.json'
assert json.loads(config.read_text())['load_extensions'][spec['require']]
PY
}

package() {
  cd "ipywidgets-8ada3542abe85fdc52e2bfeeecc07f8db351cb9c/python/widgetsnbextension"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
