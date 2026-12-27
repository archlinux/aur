# Maintainer: Vladyslav Muntian <vladyslav_muntian@std.suitt.edu.ua>
# Contributor: Rizwan Hasan <rizwan.hasan486@gmail.com>

pkgname=detour-bin
pkgver=0.7.3
pkgrel=1
pkgdesc="Detour desktop app (Tauri shell around detour-core)"
provides=('detour')
arch=('x86_64')
url="https://detourssh.com/"
license=('AGPLv3')
depends=('libappindicator' 'webkit2gtk-4.1' 'gtk3')
source=("${pkgname}-${pkgver}-amd64.deb::https://github.com/INotSleep/Detour/releases/download/v${pkgver}/Detour_${pkgver}_amd64.deb")
sha256sums=("29d9bb49a19a4d2c388b9955dba3cb6ef6248ed016de7a470156816be8798507")

package() {
    bsdtar -xf data.tar.gz -C "${pkgdir}/"

    install -d "${pkgdir}/usr/bin"
}
