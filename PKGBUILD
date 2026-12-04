# Maintainer:  Gonçalo Pereira <goncalo_pereira@outlook.pt>

pkgname=openpnp
_pkgname=OpenPnP
pkgver=2.6_2026_03_01_12_37_59
_pkgver=2.6_2026-03-01_12-37-59.5bd404c
pkgrel=5
pkgdesc="Open Source SMT Pick and Place Hardware and Software"
arch=('aarch64' 'x86_64')
depends=('java-runtime>=11')
conflicts=('openpnp-git')
url='https://openpnp.org/'
license=('GPL3')
source=("OpenPnP-${_pkgver}.tar.gz"::"https://openpnp.s3-us-west-2.amazonaws.com/main/${_pkgver}/OpenPnP-unix-main.tar.gz"
        "OpenPnP.desktop"
        "OpenPnP.png"
        "openpnp-launcher")
sha256sums=('3950df2d39f52c501d2bd3d663c5044d769b55c83f5cbbc3909726c3f6cb8cac'
            '2fbdcf9db689c5bafa3f531211c8258f57443da6197c5a18e2384bb85a492cb9'
            '077cb8d431a443ee67636ed8454f4637042d462a6934c78f739a66abeb288176'
            '6decd7b75976b4adc2cb05cc0b729e12ecb713a012dd02e95c4041d5a842906f')

package() {
  mkdir -p "${pkgdir}/opt/${pkgname}"
  mkdir -p "${pkgdir}/usr/bin"
  cp -r "${srcdir}/${pkgname}" "${pkgdir}/opt/"
  install -m755 "$srcdir/openpnp-launcher" "$pkgdir/opt/$pkgname/OpenPnP"
  ln -s "/opt/${pkgname}/OpenPnP" "${pkgdir}/usr/bin/OpenPnP"
  ln -s OpenPnP "${pkgdir}/usr/bin/openpnp"

  # Desktop file
  install -Dm644 "${srcdir}/${_pkgname}.desktop"\
                 "${pkgdir}/usr/share/applications/${_pkgname}.desktop"

  # Icon file
  install -Dm644 "${srcdir}/OpenPnP.png"\
                 "${pkgdir}/usr/share/pixmaps/${_pkgname}.png"
}
