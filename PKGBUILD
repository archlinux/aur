# Maintainer: bombeuler <bombeuler@foxmail.com>
pkgname=muffin-editor-bin
pkgver=0.7.21
pkgrel=1
pkgdesc="Native, lightweight, block-level WYSIWYG Markdown editor built with C++ and Qt 6"
arch=('x86_64')
url="https://github.com/jstzwj/Muffin"
license=('MIT' 'LGPL-3.0-only' 'LGPL-2.1-or-later' 'BSD-3-Clause')
# Uses a self-contained Qt 6.11.1 bundle with matching input-method plugins
# (fcitx5, ibus, compose/xim), so do not depend on system Qt packages.
depends=(
  'fontconfig'
  'glibc'
  'hicolor-icon-theme'
  'libgcc'
  'libglvnd'
  'libice'
  'libsm'
  'libstdc++'
  'libx11'
  'libxcb'
  'xcb-util-cursor'
  'xcb-util-image'
  'xcb-util-keysyms'
  'xcb-util-renderutil'
  'xcb-util-wm'
)
optdepends=(
  'fcitx5: Fcitx 5 input method support'
  'ibus: IBus input method support'
  'pandoc: export to additional document formats'
)
provides=('muffin-editor')
conflicts=('muffin-editor')
options=('!strip' '!debug')
_tarball="Muffin-v${pkgver}-linux-x64.tar.gz"
noextract=("$_tarball")
source=(
  "https://github.com/jstzwj/Muffin/releases/download/v${pkgver}/${_tarball}"
  "${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/jstzwj/Muffin/v${pkgver}/LICENSE"
  "muffin-editor.desktop"
  "muffin-editor.sh"
  "muffin-mmdc.sh"
  "${pkgname}-${pkgver}-icon-16.png::https://raw.githubusercontent.com/jstzwj/Muffin/v${pkgver}/resources/app-icons/muffin-16.png"
  "${pkgname}-${pkgver}-icon-24.png::https://raw.githubusercontent.com/jstzwj/Muffin/v${pkgver}/resources/app-icons/muffin-24.png"
  "${pkgname}-${pkgver}-icon-32.png::https://raw.githubusercontent.com/jstzwj/Muffin/v${pkgver}/resources/app-icons/muffin-32.png"
  "${pkgname}-${pkgver}-icon-48.png::https://raw.githubusercontent.com/jstzwj/Muffin/v${pkgver}/resources/app-icons/muffin-48.png"
  "${pkgname}-${pkgver}-icon-64.png::https://raw.githubusercontent.com/jstzwj/Muffin/v${pkgver}/resources/app-icons/muffin-64.png"
  "${pkgname}-${pkgver}-icon-128.png::https://raw.githubusercontent.com/jstzwj/Muffin/v${pkgver}/resources/app-icons/muffin-128.png"
  "${pkgname}-${pkgver}-icon-256.png::https://raw.githubusercontent.com/jstzwj/Muffin/v${pkgver}/resources/app-icons/muffin-256.png"
  "${pkgname}-${pkgver}-icon-512.png::https://raw.githubusercontent.com/jstzwj/Muffin/v${pkgver}/resources/app-icons/muffin-512.png"
)
sha256sums=(
  'a0285303c9f534488c37a4d6333266371dac3ec1e9db80ff451cdf05e4f2ee40'
  'f7761d44e8c273aaa4d0307d44a184e024f2c52a5d5710f7310652506818a757'
  '4e9129c888c5aaee60da1bc3beabac9ad47c0251e83def1437757d72d560cecd'
  'b75702519e41bcae2435a3e9c1d817b34c3342ab6c2beb9e2e4a4df58e002786'
  'e10514ea7a90a2b1f1b366072055bf4cdf242b1f19218efcbed2ee2bc574a07c'
  '7e61a9ed0b0fc3f94eb2bf88a07fd75f7ddcbb0b420ef2957142f546e844185b'
  'e37d77a8ada1c9c5fbd32f31ea38e9e679970886ba345765d4a68c460e09684d'
  'd29110d351865da4a50a76dccfe3405b9eac7567d63104bbdf2421a4f6928eaf'
  '7fce6a5872be2619527100855575100ed20890c64db8d8614d5ef49c3dc6e583'
  '851bc7c556afc14252fd39d204f7d153a50d59f2c15b7f22fda4c57f12d939e6'
  'ca9043f3fb415e8479fb125c4d6521917cffc9856c155baef778a3850c7d13c3'
  'e47b27c569208fd72da42fc3426acb8584f580a6e5f308fdc3db3dc1c1ebb788'
  'f04b8af0b4ca27822f06c1bdf73c16f1c02899c7bd76d509552de530eb2a294f'
)

prepare() {
  rm -rf "$srcdir/muffin-app"
  install -d "$srcdir/muffin-app"
  bsdtar -xf "$srcdir/$_tarball" -C "$srcdir/muffin-app"
}

package() {
  install -d "$pkgdir/opt/muffin-editor"
  cp -a --no-preserve=ownership "$srcdir/muffin-app/." "$pkgdir/opt/muffin-editor/"

  install -d "$pkgdir/usr/share/licenses/$pkgname"
  install -Dm644 "$srcdir/${pkgname}-${pkgver}-LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  if [[ -d "$pkgdir/opt/muffin-editor/licenses" ]]; then
    cp -a --no-preserve=ownership "$pkgdir/opt/muffin-editor/licenses/." \
      "$pkgdir/usr/share/licenses/$pkgname/"
    rm -rf "$pkgdir/opt/muffin-editor/licenses"
  fi

  install -Dm755 "$srcdir/muffin-editor.sh" "$pkgdir/usr/bin/muffin-editor"
  install -Dm755 "$srcdir/muffin-mmdc.sh" "$pkgdir/usr/bin/muffin-mmdc"

  install -Dm644 "$srcdir/muffin-editor.desktop" \
    "$pkgdir/usr/share/applications/muffin-editor.desktop"

  local size
  for size in 16 24 32 48 64 128 256 512; do
    install -Dm644 "$srcdir/${pkgname}-${pkgver}-icon-${size}.png" \
      "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps/muffin-editor.png"
  done
}
