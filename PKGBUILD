# Maintainer: Nischal Dahal (broisnees) <nischaldahal01395 at gmail dot com>
pkgname=smooly-bin
pkgver=0.6.2
pkgrel=1
pkgdesc="Smooth scrolling, button remapping and gestures for any mouse (release build)"
arch=('x86_64')
url="https://github.com/panelab/smooly"
license=('MIT' 'GPL-3.0-or-later' 'OFL-1.1')   # smooly is MIT; bundled cursors are GPL-3.0 / OFL
depends=('hicolor-icon-theme')
provides=('smooly')
conflicts=('smooly')
options=('!strip' '!debug')
install=smooly.install
source=("smooly-$pkgver.AppImage::$url/releases/download/v$pkgver/smooly-$pkgver-x86_64.AppImage"
        "smooly-$pkgver-setup-files.tar.gz::$url/releases/download/v$pkgver/smooly-$pkgver-linux-setup-files.tar.gz")
noextract=("smooly-$pkgver.AppImage")
sha256sums=('451c0dea580df39e90c687fe76c4f8078b323d110194a2f8d0020ce3c3e8284f'
            '16a40185e7b3b8e132e8a7ca71522d7ae285a02aa4cc0f5304682677fb65713f')

prepare() {
  chmod +x "smooly-$pkgver.AppImage"
  rm -rf squashfs-root
  "./smooly-$pkgver.AppImage" --appimage-extract >/dev/null   # no FUSE needed at run time
}

package() {
  install -dm755 "$pkgdir/opt/smooly" "$pkgdir/usr/bin"
  cp -a squashfs-root/. "$pkgdir/opt/smooly/"
  chmod -R u+rwX,go+rX,go-w "$pkgdir/opt/smooly"
  ln -s /opt/smooly/AppRun "$pkgdir/usr/bin/smooly"
  install -Dm644 squashfs-root/usr/share/applications/com.smooly.Smooly.desktop "$pkgdir/usr/share/applications/com.smooly.Smooly.desktop"
  install -Dm644 squashfs-root/usr/share/icons/hicolor/scalable/apps/com.smooly.Smooly.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/com.smooly.Smooly.svg"
  install -Dm644 99-smooly-uinput.rules "$pkgdir/usr/lib/udev/rules.d/99-smooly-uinput.rules"
  install -Dm644 smooly.service "$pkgdir/usr/lib/systemd/user/smooly.service"
  install -dm755 "$pkgdir/usr/lib/modules-load.d"
  echo uinput > "$pkgdir/usr/lib/modules-load.d/smooly.conf"
}
