# Maintainer: lyj404 <lyj404 at proton dot me>
pkgname=keestone-bin
pkgver=1.0.5
pkgrel=1
_release_tag=v1.0.5
pkgdesc='A KeePass-compatible password manager built with Flutter'
arch=('x86_64' 'aarch64')
url='https://github.com/lyj404/keestone'
license=('Apache-2.0')
depends=('gtk3' 'libsecret' 'dbus' 'libx11' 'libxi')
makedepends=()
provides=('keestone')
conflicts=('keestone')
source_x86_64=("$url/releases/download/$_release_tag/KeeStone-$_release_tag-linux-x64.tar.gz")
source_aarch64=("$url/releases/download/$_release_tag/KeeStone-$_release_tag-linux-arm64.tar.gz")
sha256sums_x86_64=('f14e34b537271a059abc26e735b1ee52c425ba068222d513c69ffe278f5b36b0')
sha256sums_aarch64=('fdc13783f32e2aba31eb591c5729be03273b4d3329dfd7c2bc74f938564cbd66')

package() {
  cd "$srcdir"
  install -d "$pkgdir/opt/keestone"
  cp -r * "$pkgdir/opt/keestone/"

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
