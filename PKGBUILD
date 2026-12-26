# Maintainer: Yakov Till <yakov.till@gmail.com>

_name=bubus
pkgname="python-${_name}"
pkgver=1.5.6
pkgrel=1
pkgdesc="Pydantic-powered event bus with async support"
arch=('any')
url="https://github.com/browser-use/bubus"
license=('MIT')
depends=('python' 'python-aiofiles' 'python-anyio' 'python-pydantic' 'python-portalocker' 'python-typing_extensions' 'python-uuid7')
optdepends=('python-psutil: warn when CPU or memory overload slows retried operations')
makedepends=('python-build' 'python-installer' 'python-hatchling')
source=("${pkgname}-${pkgver}.tar.gz::https://files.pythonhosted.org/packages/source/${_name::1}/${_name}/${_name}-${pkgver}.tar.gz")
sha256sums=('1a5456f0a576e86613a7bd66e819891b677778320b6e291094e339b0d9df2e0d')

latestver() {
  curl -fsSL "https://pypi.org/pypi/${_name}/json" |
    python -c 'import json, sys; print(json.load(sys.stdin)["info"]["version"])'
}

build() {
  cd "${_name//-/_}-${pkgver}"
  python -m build --wheel --no-isolation
}

# The sdist ships no test suite, so this asserts the wheel's published surface:
# every shipped module imports from a throwaway install root, and one dispatch
# round-trip proves the async handler path actually runs.
check() {
  cd "${_name//-/_}-${pkgver}"
  python - <<'PY'
import asyncio
import importlib
import pathlib
import subprocess
import sys
import tempfile
import zipfile

wheel = next(pathlib.Path("dist").glob("*.whl"))
with zipfile.ZipFile(wheel) as archive:
    shipped = [name for name in archive.namelist() if name.startswith("bubus/") and name.endswith(".py")]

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

    from bubus import BaseEvent, EventBus

    class Ping(BaseEvent[str]):
        value: str

    async def roundtrip():
        bus = EventBus()
        try:
            async def handler(event):
                return f"pong:{event.value}"

            bus.on(Ping, handler)
            result = await bus.dispatch(Ping(value="x")).event_result()
            assert result == "pong:x", result
        finally:
            await bus.stop()

    asyncio.run(roundtrip())
print(f"imported {len(modules)} modules and dispatched an event")
PY
}

package() {
  cd "${_name//-/_}-${pkgver}"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
