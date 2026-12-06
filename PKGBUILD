# Maintainer: Okabe Zero-Link <okabezerolink@gmail.org>

pkgname=emuera-tty
pkgver=0.1.2
pkgrel=1
pkgdesc='An Emuera (ERB engine) reimplementation in Rust for terminals'
url='https://github.com/astartes-gaming/emuera-tty'
license=(MIT)
makedepends=('cargo')
depends=()
arch=('any')
conflicts=(emuera-tty-git)
optdepends=('kitty: recommended terminal'
            'translate-shell: in-terminal MTL support')
source=(${pkgname}-${pkgver}.zip::"${url}/archive/refs/tags/v${pkgver}.zip")
b2sums=('78cfd09d38b44e58a428557b809eb971171b38b90f27babbb8f2188c672f62833d8cd65684a3f3be1cbf641ddd63f7eafbc0759d98d887d83ce29ec35b4c76fe')

prepare() {
    cd $srcdir/$pkgname-$pkgver
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target host-tuple
}

build() {
    cd $srcdir/$pkgname-$pkgver
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --frozen --release --all-features
}

package() {
    cd $srcdir/$pkgname-$pkgver
    install -Dm0755 -t "$pkgdir/usr/bin/" "target/release/$pkgname"
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
