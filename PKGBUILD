# Maintainer: Nischal Dahal (broisnees) <nischaldahal01395 at gmail dot com>
pkgname=smooly-bin
pkgver=0.6.9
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
sha256sums=('2a21cb2380334c8398694ef8b6dc8a6aa9d388ff158c1d9a169b6aa6365447f7'
            '83df2dba9d9fd637788b9798c24e14b188a4c4352588ed0d1307caa783683533')

prepare() {
  chmod +x "smooly-$pkgver.AppImage"
  rm -rf squashfs-root
  "./smooly-$pkgver.AppImage" --appimage-extract >/dev/null   # no FUSE needed at run time
}

package() {
  install -dm755 "$pkgdir/opt/smooly" "$pkgdir/usr/bin"
  cp -a squashfs-root/. "$pkgdir/opt/smooly/"
  chmod -R u+rwX,go+rX,go-w "$pkgdir/opt/smooly"
  # A wrapper, not a symlink: AppRun finds its hooks next to $0, so through /usr/bin it
  # looked in /usr/bin/apprun-hooks/ and exited before the app started.
  printf '#!/bin/sh\nexec /opt/smooly/AppRun "$@"\n' > "$pkgdir/usr/bin/smooly"
  chmod 755 "$pkgdir/usr/bin/smooly"
  install -Dm644 squashfs-root/usr/share/applications/com.smooly.Smooly.desktop "$pkgdir/usr/share/applications/com.smooly.Smooly.desktop"
  install -Dm644 squashfs-root/usr/share/icons/hicolor/scalable/apps/com.smooly.Smooly.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/com.smooly.Smooly.svg"
  install -Dm644 99-smooly-uinput.rules "$pkgdir/usr/lib/udev/rules.d/99-smooly-uinput.rules"
  install -Dm644 smooly.service "$pkgdir/usr/lib/systemd/user/smooly.service"
  install -dm755 "$pkgdir/usr/lib/modules-load.d"
  echo uinput > "$pkgdir/usr/lib/modules-load.d/smooly.conf"
}
