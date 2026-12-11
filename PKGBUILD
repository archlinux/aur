pkgname=x3dctl
pkgver=2.0.0
pkgrel=1
pkgdesc="Lightweight utility for AMD X3D mode switching, IRQ steering, and per-process policy"
arch=('x86_64')
url="https://github.com/Unixcraft-Studios/X3Dctl"
license=('LicenseRef-BSD-3-Clause-GrandBIRDLizard')
depends=('sudo' 'libcap')
makedepends=('make' 'gcc')
backup=('etc/x3dctl.conf')
install=x3dctl.install
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/Unixcraft-Studios/X3Dctl/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('442d1866d3fccd4bbb265012042e9a48e3c11267b40f35a081b6c5b4beed1374')

build() {
  cd "${srcdir}/X3Dctl-${pkgver}"
  make
}

package() {
  cd "${srcdir}/X3Dctl-${pkgver}"

  make DESTDIR="${pkgdir}" PREFIX=/usr install

  install -Dm644 LICENSE \
      "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
