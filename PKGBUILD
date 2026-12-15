# Maintainer: Caleb Maclennan <caleb@alerque.com>

pkgname=runebender-git
pkgver=v0.1.0alpha.2.r9.gb155c7a
pkgrel=1
pkgdesc='A font editor built on the Linebender ecosystem of Rust crates (fontgarden fork)'
arch=(x86_64)
url="https://github.com/fontgarden/${pkgname%-git}"
license=(Apache)
depends=(alsa-lib
         atk
         cairo
         gdk-pixbuf2
         gtk3
         pango)
makedepends=(cargo
             protobuf
             git)
source=("$pkgname::git+$url.git")
sha256sums=('SKIP')

_srcenv() {
	cd "$pkgname"
	export CARGO_HOME="$srcdir"
	if check_option debug y; then
		export CARGO_PROFILE_RELEASE_DEBUG=2
		export CARGO_PROFILE_RELEASE_STRIP=false
	fi
	if check_option lto y; then
		export CARGO_PROFILE_RELEASE_LTO=thin
		export CARGO_PROFILE_RELEASE_CODEGEN_UNITS=1
	fi
	export CARGO_PROFILE_RELEASE_OPT_LEVEL=3
	CFLAGS+=' -fno-lto'
	export RUSTUP_TOOLCHAIN=stable
	export CARGO_TARGET_DIR=target
	export PROTOC=/usr/bin/protoc
	export PROTOC_INCLUDE=/usr/include
}

prepare() {
	_srcenv
	cargo fetch --locked --target host-tuple
}

pkgver() {
	cd "$pkgname"
	git describe --long --tags --abbrev=7 --match='v[0-9]*' |
		sed -e 's/-\(alpha\|beta\)/\1/' -e 's/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
	_srcenv
	cargo build --frozen --release --all-features
}

check() {
	_srcenv
	cargo test --frozen --all-features
}

package() {
	depends+=(libgcc_s.so)
	cd "$pkgname"
	install -Dm0755 -t "$pkgdir/usr/bin/" "target/release/${pkgname%-git}"
	install -Dm0644 -t "$pkgdir/usr/share/licenses/$pkgname/" LICENSE-{APACHE,MIT}
}
