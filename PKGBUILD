# Maintainer: tangeorange <orz@orgu.cc>
pkgname=sozoro-bin
pkgver=1.206.1
_build=376
pkgrel=1
pkgdesc="Desktop client for driving Codex, Claude and Antigravity agents"
arch=('x86_64')
url="https://github.com/K9i-0/sozoro"
license=('MIT')
options=('!strip' '!debug')
depends=('gtk3' 'libsecret' 'mpv')
provides=('cc-pocket-bin')
conflicts=('cc-pocket-bin')
makedepends=('patchelf')
source=("$pkgname-$pkgver.tar.gz::https://github.com/K9i-0/sozoro/releases/download/linux%2Fv$pkgver%2B$_build/CC-Pocket-linux-x64-v1.206.1.tar.gz"
        "com.k9i.ccpocket.desktop"
        "LICENSE::https://raw.githubusercontent.com/K9i-0/sozoro/linux%2Fv$pkgver%2B$_build/LICENSE")
sha256sums=(            '4ef9afddefd08d7458bc7917bef61b865f660ba9fd22013f22f8df5bf4011a8e'
            'SKIP'
            '738b2c95e9933f9c75149e12f3d4a258e6ec996ac64bf39b1adbf426055ff57c')

package() {
  install -d "$pkgdir/opt/sozoro"
  install -d "$pkgdir/usr/bin"
  install -d "$pkgdir/usr/share/applications"
  install -d "$pkgdir/usr/share/icons/hicolor/1024x1024/apps"
  install -d "$pkgdir/usr/share/icons/hicolor/512x512/apps"
  install -d "$pkgdir/usr/share/licenses/$pkgname"

  cp -r "$srcdir/CC-Pocket-linux-x64/"* "$pkgdir/opt/sozoro/"

  # Upstream links the bundled plugins against its CI toolchain path
  for lib in "$pkgdir/opt/sozoro/lib/"*.so; do
    [[ ${lib##*/} == libdartjni.so ]] && continue
    patchelf --set-rpath '$ORIGIN' "$lib"
  done

  ln -sf /opt/sozoro/ccpocket "$pkgdir/usr/bin/ccpocket"
  ln -sf /opt/sozoro/ccpocket "$pkgdir/usr/bin/sozoro"
  install -Dm644 "$srcdir/com.k9i.ccpocket.desktop" \
    "$pkgdir/usr/share/applications/com.k9i.ccpocket.desktop"
  install -Dm644 "$srcdir/CC-Pocket-linux-x64/data/flutter_assets/assets/icon.png" \
    "$pkgdir/usr/share/icons/hicolor/1024x1024/apps/sozoro.png"
  install -Dm644 "$srcdir/CC-Pocket-linux-x64/data/flutter_assets/assets/icon_light_theme.png" \
    "$pkgdir/usr/share/icons/hicolor/512x512/apps/sozoro.png"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
