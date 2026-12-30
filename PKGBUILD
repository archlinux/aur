pkgname=zestview
pkgver=0.1.3
_tag=v0.1.3
pkgrel=1
pkgdesc="Image viewer with HDR output"
arch=('x86_64')
url="https://github.com/lemonxah/zestview"
license=('MIT')
options=('!lto' '!debug')
depends=(
  'gcc-libs'
  'glibc'
  'libheif'
  'libglvnd'
  'libx11'
  'libxcursor'
  'libxi'
  'libxkbcommon'
  'libxkbcommon-x11'
  'vulkan-icd-loader'
  'wayland'
)
optdepends=('xdg-desktop-portal: file open dialog')
makedepends=('cargo' 'pkgconf')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_tag.tar.gz")
sha256sums=('7b384852aff00e5a5bd25fbd28806add87ba61d94de3d295a30e5068bcff2831')

prepare() {
  cd "$pkgname-${_tag#v}"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$pkgname-${_tag#v}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

package() {
  cd "$pkgname-${_tag#v}"
  pkg/stage.sh "$pkgdir/usr" target/release
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
