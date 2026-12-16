# Maintainer: tblFlip <root@tblflip.de
# Contributor: Dominik Schwaiger <mail@dominik-schwaiger.ch>

pkgname=surrealdb
pkgver=4.0.2
pkgrel=1
pkgdesc="A scalable, distributed, collaborative, document-graph database, for the realtime web"
arch=('x86_64')
url="https://github.com/surrealdb/surrealdb"
license=("BUSL-1.1")
depends=("gcc-libs" "glibc" "llvm-libs")
makedepends=("rustup" "curl" "llvm" "cmake" "binutils" "clang" "qemu-user-static" "musl" "openssl" "pkgconf" "base-devel" "protobuf")
provides=("surrealdb")
conflicts=("surrealdb-bin")

source=(
	"https://github.com/${pkgname}/${pkgname}/releases/download/v${pkgver//_/-}/LICENSE"
	"${pkgname}-${pkgver}.tar.gz::https://github.com/${pkgname}/${pkgname}/archive/refs/tags/v${pkgver//_/-}.tar.gz"
)

sha256sums=(
	"c6ced847ed26f18394b2bfdd73909f50b0a394d639305d592136014a5e6d262a"
	"4ed71cdc155e61b56b7957ccaf04fe1b364617054de21f385adcfebcf8e180d9"
)

prepare() {
	cd "$pkgname-${pkgver//_/-}" || exit
	rustup toolchain install 1.95
	rustup override set 1.95
	rustup target add "$CARCH-unknown-linux-gnu"
    cargo fetch --locked --target x86_64-unknown-linux-gnu
}

build() {
	cd "$pkgname-${pkgver//_/-}" || exit
    export CFLAGS="${CFLAGS//-flto=[^ ]*/ }"
    export CXXFLAGS="${CXXFLAGS//-flto=[^ ]*/ }"
    export LDFLAGS="${LDFLAGS//-flto=[^]*/ }"
    export LLVM_LINK_SHARED=1
    export RUSTFLAGS="-C link-arg=-lLLVM"
    cargo build --release --locked --target x86_64-unknown-linux-gnu
}

package() {
	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
	cd "$pkgname-${pkgver//_/-}" || exit
	install -Dm755 "target/$CARCH-unknown-linux-gnu/release/surreal" "$pkgdir/usr/bin/surreal"
}
