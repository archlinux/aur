# Maintainer: Nischal Dahal (broisnees) <nischaldahal01395 at gmail dot com>
pkgname=smooly-bin
pkgver=0.6.19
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
sha256sums=('940d1b86a51695a54daf6dccde26f47e88a9da24a46b6f989381ff6d29a5c25a'
            '63f97953fb3c3b0f01ba4cf5fcbcfb37dab4ff86530c89ff987fd783701d7086')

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
