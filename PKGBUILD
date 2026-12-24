# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=python-meteorjson-orjson
pkgver=0.1.0
pkgrel=1
_release=3.13.0
pkgdesc="Use MeteorJSON for orjson imports throughout the system Python environment"
arch=('any')
url="https://github.com/trailofbits/meteorjson"
license=('MPL-2.0')
depends=(python 'python-meteorjson>=3.12' 'python-meteorjson<4')
makedepends=(python-build python-installer 'python-uv-build>=0.13.13' 'python-uv-build<0.15')
# Upstream installs an import hook ahead of the real orjson module.
conflicts=(python-orjson)
source=("$pkgname-$_release.tar.gz::$url/archive/refs/tags/v$_release.tar.gz")
sha256sums=('d46e8bd3d6bb33c6d120ef81ec481dd39072247b07fcf70c27ff517943ba28f4')

prepare() {
  cd "meteorjson-$_release/orjson-compat"
  # Arch ships uv_build 0.14. Check the installed startup hook and API below.
  grep -Fq 'uv_build>=0.13.13,<0.14' pyproject.toml
  sed -i 's/uv_build>=0[.]13[.]13,<0[.]14/uv_build>=0.13.13,<0.15/' pyproject.toml
}

build() {
  cd "meteorjson-$_release/orjson-compat"
  python -m build --wheel --no-isolation
}

check() {
  cd "meteorjson-$_release/orjson-compat"
  python -m installer --destdir="$srcdir/check" dist/*.whl
  python -I - "$srcdir"/check/usr/lib/python*/site-packages <<'PY'
import site, sys
site.addsitedir(sys.argv[1])
import meteorjson, orjson
from orjson.orjson import dumps, loads
assert orjson is meteorjson
assert dumps({"key": 5}) == b'{"key":5}'
assert loads(dumps(["é", None, 1])) == ["é", None, 1]
try:
    loads(b'{')
except orjson.JSONDecodeError:
    pass
else:
    raise AssertionError("accepted incomplete JSON")
PY
}

package() {
  cd "meteorjson-$_release/orjson-compat"
  python -m installer --destdir="$pkgdir" dist/*.whl
}
