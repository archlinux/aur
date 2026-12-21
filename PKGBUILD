# Maintainer: lyj404 <lyj404 at proton dot me>
pkgname=keestone-bin
pkgver=1.1.1
pkgrel=1
_release_tag=v1.1.1
pkgdesc='A KeePass-compatible password manager built with Flutter'
arch=('x86_64' 'aarch64')
url='https://github.com/lyj404/keestone'
license=('Apache-2.0')
depends=('gtk3' 'libsecret' 'dbus' 'libx11' 'libxi')
makedepends=()
provides=('keestone')
conflicts=('keestone')
source_x86_64=("KeeStone-$_release_tag-$pkgrel-linux-x64.tar.gz::$url/releases/download/$_release_tag/KeeStone-$_release_tag-linux-x64.tar.gz")
source_aarch64=("KeeStone-$_release_tag-$pkgrel-linux-arm64.tar.gz::$url/releases/download/$_release_tag/KeeStone-$_release_tag-linux-arm64.tar.gz")
sha256sums_x86_64=('61a5bf971c8416e35fc0070d81df2fa64306fb43fdb591f47181260a8b5ec9bc')
sha256sums_aarch64=('e7b8a22f110a95b007c7f6caf03eb9debf9220f03e6ed84c0384baa03809e09c')

package() {
  cd "$srcdir"
  install -d "$pkgdir/opt/keestone"
  cp -r * "$pkgdir/opt/keestone/"
  for browser_dir in etc/opt/chrome etc/chromium; do
    install -Dm644 com.keestone.browser.json \
      "$pkgdir/$browser_dir/native-messaging-hosts/com.keestone.browser.json"
  done

  install -d "$pkgdir/usr/bin"
  ln -s /opt/keestone/keestone "$pkgdir/usr/bin/keestone"

  install -d "$pkgdir/usr/share/applications"
  cat > "$pkgdir/usr/share/applications/keestone.desktop" << EOF
[Desktop Entry]
Name=KeeStone
Comment=A KeePass-compatible password manager
Exec=/opt/keestone/keestone
Icon=keestone
Type=Application
Categories=Utility;
EOF

  install -d "$pkgdir/usr/share/icons/hicolor/256x256/apps"
  if [ -f data/app_icon.png ]; then
    install -Dm644 data/app_icon.png "$pkgdir/usr/share/icons/hicolor/256x256/apps/keestone.png"
  fi
}
