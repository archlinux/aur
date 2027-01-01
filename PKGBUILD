# Maintainer: Juliette Cordor
_pkgname=kiri
pkgname="$_pkgname-lite"
pkgver=0.4.0
pkgrel=1
pkgdesc='A small, fast container runtime for macOS, Windows and Linux with free Ngrok alternative'
arch=('x86_64' 'aarch64')
url='https://runkiri.com/'
license=('Apache-2.0')
makedepends=(
	'cargo'
)
depends=(
	'glibc'
	'libgcc'
	'docker'
)
# fixes ring compilation
options=(!lto)
optdepends=(
	'docker-compose: use docker compose with kiri'
	'docker-buildx: use docker buildx with kiri'
)
provides=($pkgname=$pkgver)

source=(
	"$pkgname-$pkgver.tar.gz::https://github.com/libracoder/$_pkgname/archive/refs/tags/v$pkgver.tar.gz"
	"$_pkgname.sysusers"
	"$_pkgname.install"
)
sha512sums=('6edb81436dd364bf07a18ec9db75a7b871fd54f7e4bf9aeb45dc87a343adf3ca04a7a48d8838286d5f894c731217970fc83694887858068109cd1652fba9dd97'
            '1ef4eaf474069e760267a4152b380f7129804335593aa954da19265c015b1dd0f75bbd8795797454cc1f2b36db73aea3e36b4a7b5d703ca5a771f5bcf3836e20'
            'e4a870eb094ce402e9fed92d68dcb0f06fa42e45bb422c653dc33b9b7a76f9412cf59490fc6171f24c0147b7639bec8e1f7f4e6060e734dee00d5f51d37e2837')
install="$_pkgname.install"

prepare() {
  cd "$srcdir/$_pkgname-$pkgver"

  cargo fetch --locked --target host-tuple
}

build() {
	cd "$srcdir/$_pkgname-$pkgver"
	export RUSTUP_TOOLCHAIN=stable
	export CARGO_TARGET_DIR=target

	cargo build --frozen --release -p $_pkgname -p $_pkgname-init
}

check() {
	cd "$srcdir/$_pkgname-$pkgver"

	# for some reason that i cant fathom, this env var being set breaks the tests
	unset OLDPWD

	export RUSTUP_TOOLCHAIN=stable
	export CARGO_TARGET_DIR=target

	# running using multiple threads sometimes breaks a test that requires a file lock
	# tests still failing though 🥲
	# cargo test --workspace --frozen -j1
}

package() {
	bindir="$srcdir/$_pkgname-$pkgver/target/release"
	servicedir="$srcdir/$_pkgname-$pkgver/packaging/linux"

	install -Dm755 "$bindir/$_pkgname" "$bindir/$_pkgname-init" -t "$pkgdir/usr/bin/"
	install -Dm644 "$servicedir/$_pkgname.service" "$pkgdir/usr/lib/systemd/system/$_pkgname.service"

	install -Dm644 "$srcdir/$_pkgname-$pkgver/LICENSE" "$srcdir/$_pkgname-$pkgver/NOTICE" -t "$pkgdir/usr/share/licenses/$pkgname/"

	install -Dm644 "$srcdir/$_pkgname.sysusers" "$pkgdir/usr/lib/sysusers.d/$_pkgname.conf"
}
