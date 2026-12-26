# Maintainer: Yakov Till <yakov.till@gmail.com>

_name=cdp-use
pkgname="python-${_name}"
pkgver=1.4.5
pkgrel=1
pkgdesc="Type-safe generator and client library for the Chrome DevTools Protocol"
arch=('any')
url="https://github.com/browser-use/cdp-use"
license=('MIT')
depends=('python' 'python-httpx' 'python-websockets' 'python-typing_extensions')
makedepends=('python-build' 'python-installer' 'python-hatchling')
source=("${pkgname}-${pkgver}.tar.gz::https://files.pythonhosted.org/packages/source/${_name::1}/${_name}/${_name//-/_}-${pkgver}.tar.gz")
sha256sums=('0da3a32df46336a03ff5a22bc6bc442cd7d2f2d50a118fd4856f29d37f6d26a0')

latestver() {
  curl -fsSL "https://pypi.org/pypi/${_name}/json" |
    python -c 'import json, sys; print(json.load(sys.stdin)["info"]["version"])'
}

build() {
  cd "${_name//-/_}-${pkgver}"
  python -m build --wheel --no-isolation
}

# The sdist ships no test suite, so this asserts the shipped surface instead:
# every module in the built wheel is imported from a throwaway install root,
# which is what proves the generated CDP domain modules reached site-packages.
check() {
  cd "${_name//-/_}-${pkgver}"
  python - <<'PY'
import importlib
import pathlib
import subprocess
import sys
import tempfile
import zipfile

wheel = next(pathlib.Path("dist").glob("*.whl"))
with zipfile.ZipFile(wheel) as archive:
    shipped = [name for name in archive.namelist() if name.startswith("cdp_use/") and name.endswith(".py")]

modules = []
for name in shipped:
    parts = name.removesuffix(".py").split("/")
    if parts[-1] == "__init__":
        parts.pop()
    modules.append(".".join(parts))
modules.sort()

with tempfile.TemporaryDirectory() as tmp:
    install = subprocess.run(
        [sys.executable, "-m", "installer", f"--destdir={tmp}", str(wheel)],
        capture_output=True,
        text=True,
    )
    assert install.returncode == 0, install.stderr
    site = next(pathlib.Path(tmp).glob("usr/lib/python3.*/site-packages"))
    sys.path.insert(0, str(site))
    for module in modules:
        importlib.import_module(module)
    client = importlib.import_module("cdp_use")
    assert callable(client.CDPClient), client.CDPClient
print(f"imported {len(modules)} modules and cdp_use.CDPClient")
PY
}

package() {
  cd "${_name//-/_}-${pkgver}"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
