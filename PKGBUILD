# Maintainer: WaylandShot contributors <https://github.com/vanlueckn/WaylandShot>
# Updated automatically by the release workflow (.github/workflows/release.yml).
pkgname=waylandshot-bin
_pkgname=waylandshot
pkgver=0.1.1
pkgrel=1
pkgdesc='ShareX-style screenshot, screen recording and upload tool for Wayland (prebuilt)'
arch=('x86_64')
url='https://github.com/vanlueckn/WaylandShot'
license=('MIT')
depends=('cairo' 'glib2' 'glibc' 'graphene' 'gtk4' 'gtk4-layer-shell' 'hicolor-icon-theme'
         'libadwaita' 'libgcc' 'openssl' 'pango' 'wayland' 'zlib')
optdepends=('grim: capture on wlroots compositors (Hyprland, Sway, niri)'
            'xdg-desktop-portal: capture on KDE/GNOME and global shortcuts'
            'wf-recorder: screen recording'
            'wl-screenrec: screen recording'
            'gpu-screen-recorder: screen recording'
            'ffmpeg: GIF recording, video converter and thumbnails'
            'tesseract: OCR'
            'ydotool: automatic scrolling in scrolling capture'
            'wlrctl: automatic scrolling in scrolling capture'
            'wl-clipboard: clipboard fallback'
            'libcanberra: capture sound')
provides=("$_pkgname")
conflicts=("$_pkgname")
source=("$_pkgname-$pkgver-x86_64.tar.gz::$url/releases/download/v$pkgver/waylandshot-x86_64-linux.tar.gz")
sha256sums=('214c3b468c5c87bbef2fa14d38deb58d304407314a7097b34a73e3f1459cb6d2')
_id=io.github.vanlueckn.WaylandShot

package() {
  install -Dm755 waylandshot "$pkgdir/usr/bin/waylandshot"
  install -Dm644 "data/$_id.desktop" -t "$pkgdir/usr/share/applications"
  install -Dm644 "data/$_id.svg" -t "$pkgdir/usr/share/icons/hicolor/scalable/apps"
  install -Dm644 "data/$_id.metainfo.xml" -t "$pkgdir/usr/share/metainfo"
  install -Dm644 "data/$_id.xml" -t "$pkgdir/usr/share/mime/packages"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname"
}
