# Maintainer: Rodney van den Velden <rodney@dfagaming.nl>

_pkgname=paceman
pkgname=${_pkgname}-bin
pkgver=0.7.3
pkgrel=2
pkgdesc='Standalone application or Julti plugin to track and upload runs to PaceMan.gg.'
arch=('x86_64')
url='https://github.com/PaceMan-MCSR/PaceMan-Tracker'
license=('MIT')
depends=(java-runtime)
provides=('paceman')
conflicts=('paceman' 'paceman-git')
source=("paceman-tracker-${pkgver}.jar::$url/releases/download/v${pkgver}/paceman-tracker-${pkgver}.jar"
        "launcher.sh"
        "paceman.desktop"
        "icon.png")
sha256sums=('763ad63b17eab432636c227bbd005fc10878ad4f559efdb934499577bc2d3d1a'
            'a82dca3b983b336b8b3a20d0c0f0a064cb581532bdcc38a3161e5c51547c8fbc'
            'e58ddcb7fb0deaf77fa9471dd7e15882af72ec53d0f284bc1cb59771f430a5a2'
            '1b289e084844c8f6a59399a6ca951160cbfbfed92c8e7787ee7df0ff183d739f')

package() {
  cd "$srcdir"

  install -dm755 "${pkgdir}/usr/share/${_pkgname}"
  install -Dm755 "launcher.sh" "${pkgdir}/usr/bin/paceman"
  install -Dm755 "paceman-tracker-${pkgver}.jar" "${pkgdir}/usr/share/${_pkgname}/paceman.jar"
  install -Dm755 "paceman.desktop" "${pkgdir}/usr/share/applications/paceman.desktop"
  install -Dm644 "icon.png" "${pkgdir}/usr/share/pixmaps/paceman.png"
}
