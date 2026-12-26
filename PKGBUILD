# Maintainer: Pavel Dobiáš <git at paveldobias dot eu>

pkgname=kation-bin
pkgver=0.5.2
_pkgver_rel=1
pkgrel=1
pkgdesc="Unofficial Proton Drive client for KDE Plasma"
arch=('x86_64')
url="https://github.com/hleroy/kation"
license=('GPL-2.0-or-later' 'MIT' 'LGPL-3.0-or-later')
depends=(
    'libgcc'
    'libstdc++'
    'glibc'
    'hicolor-icon-theme'
    'qt6-base'
    'kcmutils'
    'kconfig'
    'kcoreaddons'
    'kdbusaddons'
    'ki18n'
    'kio'
    'knotifications'
    'kstatusnotifieritem'
    'kwindowsystem'
    'libsecret'
)
optdepends=(
    'dolphin: protondrive:/, sync emblems and context menu in the file manager'
    'systemsettings: Kation settings in System Settings'
    'kwallet: keyring for the Proton session (or gnome-keyring)'
)
install=$pkgname.install
provides=("kation")
conflicts=("kation")
options=(!debug !strip)
source=("${pkgname}-${pkgver}.tar.zst::${url}/releases/download/v${pkgver}/kation-${pkgver}-${_pkgver_rel}-x86_64.pkg.tar.zst")
sha256sums=('f5507e75bf988b0baf5f0079301b47a72f35d9b939403223c51481a05e042e2f')

package() {
    cp -r "${srcdir}/usr" "${pkgdir}/usr"
}
