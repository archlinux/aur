# Maintainer: Fabio Gomes da Silva <fabiogsilva@disroot.org>

pkgname=henwatch-ps5
pkgver=0.10.0
pkgrel=1
pkgdesc='Avisa quando os projetos de homebrew do PS5 mudam no GitHub'
arch=('x86_64')
url='https://github.com/fabiogomes95/henwatch-ps5'
license=('GPL-3.0-only')
depends=('gcc-libs' 'glibc' 'hicolor-icon-theme' 'qt6-base' 'qt6-declarative' 'qt6-svg')
makedepends=('cargo' 'git')
# O código C++ gerado pelo cxx-qt não liga com o LTO do makepkg.
options=('!lto')
source=("git+$url.git#tag=v$pkgver")
sha256sums=('SKIP')

prepare() {
  cd "$pkgname"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$pkgname"
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target QMAKE=/usr/bin/qmake6
  cargo build --frozen --release -p henwatch-app
}

check() {
  cd "$pkgname"
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
  cargo test --frozen --release -p henwatch-core
}

package() {
  cd "$pkgname"
  local id=io.github.fabiogomes95.henwatch
  install -Dm755 target/release/henwatch "$pkgdir/usr/bin/henwatch"
  install -Dm644 "pacotes/linux/$id.desktop" "$pkgdir/usr/share/applications/$id.desktop"
  install -Dm644 "pacotes/linux/$id.metainfo.xml" "$pkgdir/usr/share/metainfo/$id.metainfo.xml"
  install -Dm644 crates/henwatch-app/qml/icones/app.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/$id.svg"
}
