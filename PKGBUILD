# Maintainer: Rodney van den Velden <rodney@dfagaming.nl>

_pkgname=paceman-aa
pkgname=${_pkgname}-bin
pkgver=0.4.0
pkgrel=1
pkgdesc='Standalone application or Julti/Jingle plugin to track AA runs for PaceMan.gg. '
arch=('x86_64')
url='https://github.com/PaceMan-MCSR/PaceMan-AA-Tracker'
license=('MIT')
depends=(java-runtime)
provides=('paceman-aa')
conflicts=('paceman-aa' 'paceman-aa-git')
source=("paceman-aa-tracker-${pkgver}.jar::$url/releases/download/v${pkgver}/paceman-aa-tracker-${pkgver}.jar"
        "launcher.sh"
        "paceman-aa.desktop"
        "icon.png")
sha256sums=('84784e328a3c8b272498604a39c37d7dc67a0a3d64895f3b7d2c66b997fc0153'
            '211ac3eceac53bf207ca9f08abb11c6908e5b7af532e0d81a2aa5a193e5a6e87'
            'f0d4f43751f107955981867aa55a6df094e02b8f950199885730d0efd337bebb'
            '1b289e084844c8f6a59399a6ca951160cbfbfed92c8e7787ee7df0ff183d739f')

package() {
  cd "$srcdir"

  install -dm755 "${pkgdir}/usr/share/${_pkgname}"
  install -Dm755 "launcher.sh" "${pkgdir}/usr/bin/paceman-aa"
  install -Dm755 "paceman-aa-tracker-${pkgver}.jar" "${pkgdir}/usr/share/${_pkgname}/paceman-aa.jar"
  install -Dm755 "paceman-aa.desktop" "${pkgdir}/usr/share/applications/paceman-aa.desktop"
  install -Dm644 "icon.png" "${pkgdir}/usr/share/pixmaps/paceman-aa.png"
}
