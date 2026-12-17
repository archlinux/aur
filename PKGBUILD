# Maintainer: Javier Tia <floss@jetm.me>
# Old Maintainers:
# - Eric Engestrom <aur [at] engestrom [dot] ch>
# - Sirish <aditya [at] saky [dot] in>

pkgname=lavacli
pkgver=3.3.0
pkgrel=1
pkgdesc="Command line interface for LAVA"
arch=('any')
url="https://gitlab.com/lava/lavacli"
license=('AGPL3')
source=("$url/-/archive/v$pkgver/lavacli-v$pkgver.tar.gz")
sha256sums=('78eb4f28b0a8489f4f3f62bebda0a099dfb317f6a5eeb4197757e2d07b727859')
depends=(python python-{aiohttp,jinja,requests,ruamel-yaml,voluptuous})
makedepends=(python-build python-installer python-setuptools python-wheel)

build() {
  cd "lavacli-v${pkgver}"
  python -m build --wheel --no-isolation
}

package() {
  cd "lavacli-v${pkgver}"
  python -m installer --destdir="$pkgdir" dist/*.whl
}
