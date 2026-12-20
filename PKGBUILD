# Maintainer: lyj404 <lyj404 at proton dot me>
pkgname=keestone-bin
pkgver=1.1.0
pkgrel=1
_release_tag=v1.1.0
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
sha256sums_x86_64=('57b97aaa9a972936dc889efe2e020245ffbcf9e6661c45fbe608a5f3403cbe8f')
sha256sums_aarch64=('f4af0610805f46c5a734f2807e8a809127149f4b671641fcad3d99b81d2845d2')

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
