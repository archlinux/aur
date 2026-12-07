# Maintainer: Hakan İSMAİL <hakanismail53@gmail.com>
# The server for a desktop session (menu entry and tray) and as a system service
# (systemd unit and service user). The app updates it with the release's Arch
# package, which holds the same files. It replaces rclone-manager-headless, the
# RClone Manager Headless app (0.3.6 and older), whose settings it keeps using.
pkgname=rclone-manager-server
releasetag=0.3.8
pkgver=0.3.8
pkgrel=1
pkgdesc="Manage Rclone from your browser, with a system tray or as a system service (no GUI libraries)"
arch=('x86_64' 'aarch64')
url="https://github.com/Zarestia-Dev/rclone-manager"
license=('GPL-3.0-or-later')
depends=('glibc' 'gcc-libs' 'dbus' 'hicolor-icon-theme')
optdepends=('rclone: for cloud storage operations'
            'fuse3: for mounting remote filesystems')
provides=('rclone-manager-headless')
conflicts=('rclone-manager-headless')
replaces=('rclone-manager-headless')
options=('!strip' '!debug')
install=rclone-manager-server.install
# The release's Arch package (backend/server/package/nfpm.yaml): the server, the
# systemd unit, its user and state folder, and the path the RClone Manager Headless
# app ran from. makepkg unpacks it; its metadata files are left behind.
source_x86_64=("${url}/releases/download/server-v${releasetag}/${pkgname}-${pkgver}-linux-x64.pkg.tar.zst")
source_aarch64=("${url}/releases/download/server-v${releasetag}/${pkgname}-${pkgver}-linux-arm64.pkg.tar.zst")
sha256sums_x86_64=('df753764e767cd886f16f72bd76f5082190e0173ed48596c37dd57e0f5b61528')
sha256sums_aarch64=('2da108e41fa77e7ef1886593be8f3d5f118c8f3524234a659a97a07ac5d246c7')

package() {
  cp -a "${srcdir}/usr" "${pkgdir}/"
}
