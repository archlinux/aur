# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=python-teleop
pkgver=0.1.5
pkgrel=1
pkgdesc="WebXR teleoperation of robot arms using a phone"
arch=('any')
url="https://github.com/SpesRobotics/teleop"
license=('Apache-2.0')
depends=(python openssl python-fastapi uvicorn python-websockets python-numpy python-transforms3d python-requests python-websocket-client python-pytest)
makedepends=(python-build python-installer python-wheel python-setuptools)
_tag=0.1.5
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_tag.tar.gz")
sha256sums=('7290fb5f3dcb4566ea37aeada20586ed7cb6db7487c41a20d4529de8ea5abeac')

prepare() {
  cd "teleop-$pkgver"
  # Never install upstream's shared TLS identity. Create one per server run.
  rm teleop/{key,cert}.pem
  sed -i 's/"cert.pem", "key.pem", //' pyproject.toml
  python - <<'PYTHON'
from pathlib import Path
path = Path("teleop/__init__.py")
src = path.read_text()
start = src.index("        ssl_keyfile =")
end = src.index("        uvicorn.run(", start)
src = src[:start] + """        import subprocess
        import tempfile
        tls = tempfile.TemporaryDirectory()
        ssl_keyfile = os.path.join(tls.name, 'key.pem')
        ssl_certfile = os.path.join(tls.name, 'cert.pem')
        subprocess.run(['/usr/bin/openssl', 'req', '-x509', '-newkey', 'ec',
                        '-pkeyopt', 'ec_paramgen_curve:P-256', '-noenc',
                        '-subj', '/CN=localhost', '-days', '1',
                        '-keyout', ssl_keyfile, '-out', ssl_certfile], check=True)

""" + src[end:]
path.write_text(src)
PYTHON
}

build() {
  cd "teleop-0.1.5"
  python -m build --wheel --no-isolation
}

check() {
  local site="$srcdir/check/usr/lib/python$(python -c 'import sys; print("%d.%d" % sys.version_info[:2])')/site-packages"
  python -m installer --destdir="$srcdir/check" "teleop-0.1.5"/dist/*.whl
  export PYTHONPATH="$site"
  python -P - <<'PY'
import numpy as np
import teleop
from pathlib import Path
base = Path(teleop.__file__).parent
assert not list(base.rglob('*.pem'))
assert (base/'index.html').is_file()
left = np.eye(4)
right = left.copy()
right[0,3] = 2
assert np.allclose(teleop.interpolate_transforms(left, right, 0.5)[:3,3], [1,0,0])
PY
  NO_PROXY=localhost,127.0.0.1 python -P -m pytest -q teleop-$pkgver/tests
}

package() {
  cd "teleop-0.1.5"
  python -m installer --destdir="$pkgdir" dist/*.whl
}
