# Maintainer: TheElevatedOne <adam.mlady@elevated.red>

pkgname=beluga-bin
_pkgname=beluga
pkgver=1.6.0
pkgrel=1
pkgdesc='File manager written with plain GTK 4, a rewrite of KDE Dolphin without Qt or KDE Frameworks (prebuilt)'
arch=('x86_64')
url='https://github.com/TheElevatedOne/beluga'
license=('GPL-2.0-or-later')
depends=('libgcc' 'libstdc++' 'glibc' 'glib2' 'gtk4' 'gdk-pixbuf2' 'pango' 'cairo' 'libarchive' 'ffmpeg')
optdepends=('udisks2: drives and partitions in the Places panel'
            'tumbler: previews of videos and documents'
            'gvfs: network locations such as sftp:// and smb://'
            'gvfs-mtp: phones and players (MTP) under Devices'
            'gvfs-gphoto2: cameras and phones in photo mode (PTP) under Devices'
            'gvfs-afc: iPhones and iPads under Devices'
            'xdg-desktop-portal: Beluga as the file chooser of other programs'
            'polkit: View › Act as Administrator (with a polkit agent)')
provides=("beluga=$pkgver")
conflicts=('beluga')
# The release binary is built on Arch Linux by the GitHub workflow and already stripped.
options=('!debug' '!strip')
# Release tags have no "v" prefix. Run updpkgsums after the release is published.
source_x86_64=("$url/releases/download/$pkgver/$_pkgname-$pkgver-linux-x86_64.tar.gz")
sha256sums_x86_64=('5b7bad8887d93e9c946a15031cc993247a5383d65e46f09ab930d3f39e795170')

package() {
  cd "$_pkgname-$pkgver-linux-$CARCH"
  install -Dm755 bin/beluga -t "$pkgdir/usr/bin"
  find share -type f -exec install -Dm644 {} "$pkgdir/usr/{}" \;
  install -Dm644 README.md CHANGELOG.md -t "$pkgdir/usr/share/doc/$_pkgname"
  install -Dm644 COPYING -t "$pkgdir/usr/share/licenses/$pkgname"
}
