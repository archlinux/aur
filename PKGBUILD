# Maintainer: Hakan İSMAİL <hakanismail53@gmail.com>
pkgname=rclone-manager
# The desktop app. The app updates it with the release's Arch package, which holds
# the same files (backend/desktop/linux/nfpm.yaml).
pkgname=rclone-manager
releasetag=0.3.8
pkgver=0.3.8
pkgrel=1
pkgdesc="User-friendly GUI for Rclone"
arch=('x86_64' 'aarch64')
url="https://github.com/Zarestia-Dev/rclone-manager"
license=('GPL-3.0-or-later')
depends=('cairo' 'desktop-file-utils' 'gdk-pixbuf2' 'glib2' 'gtk3' 'hicolor-icon-theme' 'pango' 'webkit2gtk-4.1' 'libayatana-appindicator')
optdepends=('rclone: for cloud storage operations'
            'fuse3: for mounting remote filesystems')
options=('!strip' '!debug')
install=rclone-manager.install
# makepkg unpacks the Arch package; its metadata files are left behind.
source_x86_64=("${url}/releases/download/v${releasetag}/${pkgname}-${pkgver}-linux-x64.pkg.tar.zst")
source_aarch64=("${url}/releases/download/v${releasetag}/${pkgname}-${pkgver}-linux-arm64.pkg.tar.zst")
sha256sums_x86_64=('fedc9443215df4fd84803ae2f494ad0eaab82fb5a7f3c0b1c18a7ce6d1fc3618')
sha256sums_aarch64=('bf48ced1da5407124800801f7752cb8119796369908cb4e1389965fdbab00fa3')

package() {
  cp -a "${srcdir}/usr" "${pkgdir}/"
}
