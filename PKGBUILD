# Maintainer: Michael Arthur Long <adhaxclient at hotmail dot com>
# Co-maintainer: crazybrain <crazybrain + aur at tuta dot com>
# Co-maintainer: Zachary M <minein12 at protonmail dot com>

_pkgname=min-ed-launcher
pkgname=${_pkgname}-bin
pkgver=0.14.0
pkgrel=3
pkgdesc="Minimal Elite Dangerous Launcher"
arch=('x86_64')
url="https://github.com/Rfvgyhn/min-ed-launcher"
license=('MIT')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=(!strip)
depends=('libstdc++'
         'hicolor-icon-theme')
checkdepends=('desktop-file-utils')
install="${_pkgname}.install"
source=("${url}/releases/download/v${pkgver}/${_pkgname}_v${pkgver}_linux-x64.tar.gz"
	"${_pkgname}.install"
	"https://raw.githubusercontent.com/rfvgyhn/min-ed-launcher/refs/tags/v${pkgver}/LICENSE")
sha512sums=('5f513241f983b83918f0ce683564ee92161a5523129846bdbd71815f4f9b4c5de865d1e28a255c9772c789ea714b08a3c5fcc50ab15692174ed0f51ffea6626c'
            '33d77b3f3511bf97f5166a8a909744954e1047929dc416db2fe76b0bd52425e02ceba8cad0a416df53e004ca48e68f7bbfd1227e015253345c8495e691b07e2f'
            '8664dcf2fb72016576f5ad480aba00078d4034eebdc4afd464d67c1811eeb4f3d0e689b738a93642826202c82b9950a3c1f4f18894ab89a4b07a55406f178d32')

check() {
    cd "$srcdir/${_pkgname}_v${pkgver}_linux-x64"
    desktop-file-validate min-ed-launcher.desktop
}

package() {
  # Copy files
  cd "$srcdir/${_pkgname}_v${pkgver}_linux-x64"
  install -Dm755 MinEdLauncher "${pkgdir}"/usr/bin/MinEdLauncher
  install -Dm644 ../LICENSE "${pkgdir}"/usr/share/licenses/"${pkgname}"/LICENSE
  install -Dm644 min-ed-launcher.desktop "${pkgdir}"/usr/share/applications/min-ed-launcher.desktop
  install -Dm644 min-ed-launcher.svg "${pkgdir}"/usr/share/icons/hicolor/scalable/apps/min-ed-launcher.svg

  # Make symlink
  ln -sf /usr/bin/MinEdLauncher "${pkgdir}"/usr/bin/minedlauncher
}
