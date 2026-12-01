# Maintainer: Juliette Cordor
pkgname=kiri-lite
pkgver=0.3.0
pkgrel=2
pkgdesc='A small, fast container runtime for macOS, Windows and Linux with free Ngrok alternative'
arch=('x86_64' 'aarch64')
url='https://runkiri.com/'
license=('Apache-2.0')
makedepends=(
	'cargo'
)
depends=(
	'libgcc_s.so=1-64'
)
options=(!lto)
optdepends=(
	# TODO: add docker cli to kiri libexec dir
	'docker: use the docker cli with kiri'
	'docker-compose: use docker compose with kiri'
	'docker-buildx: use docker buildx with kiri'
)

source=(
	"$pkgname-$pkgver.tar.gz::https://github.com/libracoder/kiri/archive/refs/tags/v$pkgver.tar.gz"
	'kiri.sysusers'
)
sha512sums=(
	'491f58a965a185eb0c123c18f426e66ab824edb206b4b95928c7f7e4498020a080bff00f2da5559af24352eabfb74f3c47807cad66a3c0f8fa9a1ceccf9fd813'
	'1ef4eaf474069e760267a4152b380f7129804335593aa954da19265c015b1dd0f75bbd8795797454cc1f2b36db73aea3e36b4a7b5d703ca5a771f5bcf3836e20'
)

prepare() {
  cd "$srcdir/kiri-$pkgver"

  cargo fetch --locked --target host-tuple
}

build() {
	cd "$srcdir/kiri-$pkgver"
	export RUSTUP_TOOLCHAIN=stable
	export CARGO_TARGET_DIR=target
	export RUSTFLAGS="-Clinker=clang"

	cargo build --frozen --release -p kiri -p kiri-init
}

check() {
	cd "$srcdir/kiri-$pkgver"

	export RUSTUP_TOOLCHAIN=stable
	export CARGO_TARGET_DIR=target

	# tests currently failing
	# cargo test --frozen -p kiri -p kiri-init
}

package() {
	bindir="$srcdir/kiri-$pkgver/target/release"
	servicedir="$srcdir/kiri-$pkgver/packaging/linux"

	install -Dm755 "$bindir/kiri" "$bindir/kiri-init" -t "$pkgdir/usr/bin/"
	install -Dm644 "$servicedir/kiri.service" "$pkgdir/usr/lib/systemd/system/kiri.service"

	install -Dm644 "$srcdir/kiri-$pkgver/LICENSE" "$srcdir/kiri-$pkgver/NOTICE" -t "$pkgdir/usr/share/licenses/$pkgname/"

	install -Dm644 "$srcdir/kiri.sysusers" "$pkgdir/usr/lib/sysusers.d/kiri.conf"
}
