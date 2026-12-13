# Maintainer: Dani Rodríguez <dani@danirod.es>
# Contributor: Carlos Aznarán <caznaranl@uni.pe>
# Contributor: Luis Martinez <luis dot martinez at disroot dot org>
# Contributor: Bjoern Franke <bjo+aur@schafweide.org>
# Contributor: Daniel Moch <daniel AT danielmoch DOT com>
# Contributor: gue5t <gue5t@aur.archlinux.org>
_base=Mastodon.py
pkgname=python-mastodon
pkgver=2.4.0
pkgrel=1
pkgdesc="Python wrapper for the Mastodon API"
arch=(any)
url="https://github.com/halcy/${_base}"
license=(MIT)
depends=(python-requests python-dateutil python-decorator)
makedepends=(python-build python-installer python-setuptools python-wheel)
optdepends=(
  'python-cryptography: webpush support'
  'python-graphemeu: support for the get_status_length function, if required'
  'python-halcy-blurhash: support for blurring medias using blurhash'
  'python-http-ece: webpush support'
  'python-magic: use libmagic for file type identification'
  'python-websocket-client: websocket streaming support'
)
checkdepends=(
    python-pytest-cov
    python-vcrpy
    python-pytest-recording
    python-pytest-mock
    python-requests-mock

    python-cryptography
    python-graphemeu
    python-halcy-blurhash
    python-http-ece
    python-magic
)
source=(${_base}-${pkgver}.tar.gz::${url}/archive/v${pkgver}.tar.gz)
sha512sums=('5ecdc4325922ed13e108e959a3e18604be63c545a8d4be7fab73c49a950ec01325bdf50e4b13d137dbab33e842a387ed8610a10742814418ec1ad6f78cb262cc')

build() {
  cd ${_base}-${pkgver}
  python -m build --wheel --no-isolation
}

check() {
  cd ${_base}-${pkgver}
  python -m pytest
}

package() {
  cd ${_base}-${pkgver}
  PYTHONPYCACHEPREFIX="${PWD}/.cache/cpython/" python -m installer --destdir="${pkgdir}" dist/*.whl
  install -Dm 644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
