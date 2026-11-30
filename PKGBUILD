# Maintainer: Inknyto <mbaye.sene.etu[at]esmt.sn>

pkgname="python-chromaterm2"
_remotename="ChromaTerm2"
pkgver=2.1.0
pkgrel=1
pkgdesc="Color your Terminal with RegEx! (maintained fork)"
arch=("any")
url="https://github.com/rgcr/${_remotename}"
license=("MIT")
depends=(python python-psutil python-pyaml)
makedepends=(python-setuptools python-build python-installer)
source=("$_remotename-$pkgver.tar.gz::https://github.com/rgcr/${_remotename}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=("0176576e524678373c746e0c12623a1dfc1370f001334f277cb39ae6087c16ca")
conflicts=('python-chromaterm')
provides=('python-chromaterm')
# install='python-chromaterm2.install'

build() {
  cd "${_remotename}-${pkgver}"
  python -m build --wheel --no-isolation
}

package() {
  cd "${_remotename}-${pkgver}"
  python -m installer --destdir="${pkgdir}" dist/*.whl
  # mv "${pkgdir}/usr/bin/ct" "${pkgdir}/usr/bin/chromaterm2"
  install -Dm 644 README.md -t "${pkgdir}/usr/share/doc/${pkgname}"
  install -Dm 644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

# python-chromaterm2.install
#
# post_install() { 
#   echo "You should run chromaterm2 instead of ct (to avoid conflict with extra/ct)" 
# }
# 
