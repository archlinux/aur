pkgname=zestquill
pkgver=0.1.0
_tag=v0.1.0
pkgrel=1
pkgdesc="Book editor with chapters, characters and world notes"
arch=('x86_64')
url="https://github.com/lemonxah/zestquill"
license=('MIT' 'OFL-1.1' 'ISC')
options=('!lto' '!debug')
depends=(
  'curl'
  'dbus'
  'fontconfig'
  'gcc-libs'
  'glibc'
  'hicolor-icon-theme'
  'libxkbcommon'
  'shared-mime-info'
  'util-linux'
  'vulkan-icd-loader'
  'wayland'
)
optdepends=(
  'xdg-desktop-portal: file dialogs'
  'xdg-utils: open links'
)
makedepends=('cargo')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_tag.tar.gz")
sha256sums=('03ac1eb28014c2586965ebe0484129958eb577c22172f31576905d02b4dad333')

prepare() {
  cd "$pkgname-${_tag#v}"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$pkgname-${_tag#v}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release --bin zestquill
}

package() {
  cd "$pkgname-${_tag#v}"
  install -Dm755 target/release/zestquill "$pkgdir/usr/bin/zestquill"
  local size
  for size in 16 24 32 48 64 128 256 512; do
    install -Dm644 "packaging/icons/$size.png" "$pkgdir/usr/share/icons/hicolor/${size}x$size/apps/zestquill.png"
  done
  install -Dm644 packaging/icons/zestquill.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/zestquill.svg"
  install -Dm644 packaging/zestquill.desktop "$pkgdir/usr/share/applications/zestquill.desktop"
  install -Dm644 packaging/zestquill.xml "$pkgdir/usr/share/mime/packages/zestquill.xml"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE licences/*
}
