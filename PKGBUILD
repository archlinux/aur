# Maintainer: skint007 <archlinux.repose742@passmail.net>
pkgname=yay-sys-tray-bin
pkgver=1.7.1
pkgrel=1
pkgdesc="Arch Linux system tray update checker using yay (prebuilt binary)"
arch=('x86_64')
url="https://github.com/skint007/yay-sys-tray"
license=('MIT')
depends=(webkit2gtk-4.1 gtk3 libayatana-appindicator pacman-contrib yay)
optdepends=('tailscale: remote server update checking via Tailscale'
            'openssh: SSH access for remote server update checks')
provides=('yay-sys-tray')
conflicts=('yay-sys-tray' 'yay-sys-tray-git')
install=yay-sys-tray-bin.install
source=("yay-sys-tray-${pkgver}-x86_64.tar.gz::${url}/releases/download/v${pkgver}/yay-sys-tray-${pkgver}-x86_64.tar.gz")
# Checksum is recomputed and stamped by the release CI (build.yml -> aur-bin job).
sha256sums=('8c68848c580338eaf8a5ac0f46c524adb02e9c2501bcea495fcb225b4df7585d')

package() {
    install -Dm755 "${srcdir}/yay-sys-tray" "${pkgdir}/usr/bin/yay-sys-tray"
    install -Dm644 "${srcdir}/yay-sys-tray.desktop" "${pkgdir}/usr/share/applications/yay-sys-tray.desktop"
    install -Dm644 "${srcdir}/yay-sys-tray.service" "${pkgdir}/usr/lib/systemd/user/yay-sys-tray.service"
    install -Dm644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
