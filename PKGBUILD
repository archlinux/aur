# Maintainer: Hakan İSMAİL <hakanismail53@gmail.com>
pkgname=rclone-manager
# The desktop app. The app updates it with the release's Arch package, which holds
# the same files (backend/desktop/linux/nfpm.yaml).
pkgname=rclone-manager
releasetag=0.3.9
pkgver=0.3.9
pkgrel=1
pkgdesc="User-friendly GUI for Rclone"
arch=('x86_64' 'aarch64')
url="https://github.com/Zarestia-Dev/rclone-manager"
license=('GPL-3.0-or-later')
depends=('cairo' 'desktop-file-utils' 'gdk-pixbuf2' 'glib2' 'gtk3' 'hicolor-icon-theme' 'pango' 'webkit2gtk-4.1' 'libayatana-appindicator')
optdepends=('fuse3: for mounting remote filesystems')
options=('!strip' '!debug')
install=rclone-manager.install
# makepkg unpacks the Arch package; its metadata files are left behind.
source_x86_64=("${url}/releases/download/v${releasetag}/${pkgname}-${pkgver}-linux-x64.pkg.tar.zst")
source_aarch64=("${url}/releases/download/v${releasetag}/${pkgname}-${pkgver}-linux-arm64.pkg.tar.zst")
sha256sums_x86_64=('55c2bbcc3ca33ac0ccb4aeab576a2403cf6990aa857ef81ba429cfc2d34a00ed')
sha256sums_aarch64=('6f9a1eb6516eb6fbd1afc4e8493e587e1235826a8332772771a515113ade2b38')

package() {
  cp -a "${srcdir}/usr" "${pkgdir}/"
}
