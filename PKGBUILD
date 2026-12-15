# Maintainer: Akusen <akudesyn@gmail.com>
pkgname=rizoma
pkgver=1.3.0
pkgrel=1
pkgdesc="File manager for Linux, a Genoma app in Bioma's style"
arch=('any')
url="https://github.com/AkusenArcade/Rizoma"
license=('MIT')
# genoma reads, copies and draws all of it; the thumbnails other programs make
# come from theirs.
depends=('genoma>=0.1.36' 'hicolor-icon-theme' 'shared-mime-info')
optdepends=('udisks2: drives mounted and ejected'
            'gvfs: folders on other machines over SFTP'
            'gvfs-smb: Windows and NAS shares'
            'xdg-desktop-portal: the Open and Save dialogs of other programs'
            'bubblewrap: other programs'"'"' thumbnailers, sandboxed'
            'ffmpegthumbnailer: thumbnails of videos'
            'poppler-glib: thumbnails of PDFs'
            'xdg-terminal-exec: the desktop'"'"'s own terminal'
            'ttf-ibm-plex: the names'"'"' serif when the desktop names no font')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('9422eb86a8e4ed22cc0a8b2ebe54866eb5a0bfa24089cd29febb081d259f4a9a')

package() {
  cd "Rizoma-$pkgver"
  install -dm755 "$pkgdir/usr/share/rizoma"
  cp -r genoma/. "$pkgdir/usr/share/rizoma/"
  install -Dm755 rizoma                       "$pkgdir/usr/bin/rizoma"
  install -Dm644 dev.akusen.rizoma.desktop    "$pkgdir/usr/share/applications/dev.akusen.rizoma.desktop"
  install -Dm644 assets/rizoma.svg            "$pkgdir/usr/share/icons/hicolor/scalable/apps/dev.akusen.rizoma.svg"
  # Every program's Open and Save dialog, once switched on in Rizoma.
  install -Dm644 dist/rizoma.portal           "$pkgdir/usr/share/xdg-desktop-portal/portals/rizoma.portal"
  install -Dm644 dist/org.freedesktop.impl.portal.desktop.rizoma.service \
                                              "$pkgdir/usr/share/dbus-1/services/org.freedesktop.impl.portal.desktop.rizoma.service"
  install -Dm644 LICENSE                      "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
