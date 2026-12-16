# Maintainer: baldric <jamesdanielsouth [at] gmail [dot] com>

pkgname=chyron-bin
pkgver=0.7.6
pkgrel=1
pkgdesc='A CLI text scroller/split-flap for Linux, written in OCaml'
arch=('x86_64')
url='https://github.com/jamessouth/chyron'
license=('MIT')
options=('!debug')
depends=('glibc')
provides=('chyron')
conflicts=('chyron')
source=(
  "${pkgname}-${pkgver}::${url}/releases/download/v${pkgver}/chyron"
  "${pkgname}-${pkgver}-LICENSE::${url}/releases/download/v${pkgver}/LICENSE"
)
b2sums=('e902a9bd0c765ad48de732b3ee976c2a81b0a30ef8c8e9635f37e0f5ba53d585b7ed25faa693e6242d531f29b9ff8d713dc54f4fd1b571c6c0131f538987b182'
        '19b0c78a0769f7841b2b05816eb16f7bee75d28e34ae1b8b58829368401570529142783fe01f591f3ccbb01abe42c3272637dbddd0d47a07b58d5bc9c043cf0a')
package() {
  install -Dm755 "${srcdir}/${pkgname}-${pkgver}" "${pkgdir}/usr/bin/chyron"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

