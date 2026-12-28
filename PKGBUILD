# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=hermes-hud
pkgver=0.6.0
pkgrel=1
pkgdesc="TUI monitor for the Hermes AI agent"
arch=('any')
url="https://github.com/joeynyc/hermes-hud"
license=('MIT')
depends=('python' 'python-textual' 'python-yaml')
makedepends=('python-build' 'python-installer' 'python-wheel' 'python-setuptools')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/joeynyc/hermes-hud/archive/v${pkgver}.tar.gz")
sha256sums=('e802865d06ce764366d42be1f8d1a94b0983a80ac1ddc80251d79c8a6485afeb')

build() {
  cd "hermes-hud-${pkgver}"
  python -m build --wheel --no-isolation
}

package() {
  cd "hermes-hud-${pkgver}"
  python -m installer --destdir="${pkgdir}" dist/*.whl
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
