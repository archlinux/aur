# Maintainer: myuki <mioki dot cinnamon650 at 8shield dot net>

pkgname=plasma6-applets-application-title-bar
pkgver=0.10.0
pkgrel=1
pkgdesc="KDE Plasma 6 widget with window title and controls"
arch=('any')
url="https://github.com/antroids/application-title-bar"
license=('GPL-3.0-or-later')
depends=(
    'kcmutils'
    'kirigami'
    'kwindowsystem'
    'libplasma'
    'plasma-workspace'
    'plasma5support'
    'qt6-declarative'
)
optdepends=(
    'kconfig: enables the borderless maximized windows setting'
    'ksvg: enables Aurorae window decoration icons'
)
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
b2sums=('cc57ae6b7b720e61ac3536ff021f0494b4d3735f8318790eec9ca63cefb36363557343a33f74c7ad69de9730bfb3ccfbfd89ee1f696d1eaae4ea2e3624bfbe98')

package() {
    cd "application-title-bar-${pkgver}"
    install -dm755 "${pkgdir}/usr/share/plasma/plasmoids/com.github.antroids.application-title-bar"
    cp -r package/. "${pkgdir}/usr/share/plasma/plasmoids/com.github.antroids.application-title-bar/"
}

