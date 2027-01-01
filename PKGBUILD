# Maintainer: Igor Tolmachev <me@igorek.dev>
pkgname=v2rs
pkgver=1.1.0
pkgrel=1
pkgdesc="A small CLI for managing xray proxy"
arch=('x86_64')
url="https://git.igorek.dev/igorechek06/v2rs"
license=('GPL-3.0-or-later')
depends=('systemd' 'iproute2' 'gcc-libs' 'glibc')
optdepends=(
	'xray: system xray and geo files (v2rs xray sync system, v2rs geo sync system)'
	'openresolv: resolvconf dns provider without systemd-resolved'
)
makedepends=('cargo')
options=('!lto')
install=v2rs.install
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=('d73dbdfa9a28f404abf5813b61c27c9b327bdf44886dbb75e5fe0392fe8f67d5')

prepare() {
	cd "$pkgname"
	export RUSTUP_TOOLCHAIN=stable
	cargo fetch --locked --target host-tuple
}

build() {
	cd "$pkgname"
	export RUSTUP_TOOLCHAIN=stable
	export CARGO_TARGET_DIR=target
	cargo build --frozen --release --all-features
}

package() {
	cd "$pkgname"
	install -Dm755 "target/release/$pkgname" "$pkgdir/usr/bin/$pkgname"
	install -Dm644 "$pkgname.service" "$pkgdir/usr/lib/systemd/system/$pkgname.service"

	local PATH="$pkgdir/usr/bin:$PATH"
	COMPLETE=bash v2rs | install -Dm644 /dev/stdin "$pkgdir/usr/share/bash-completion/completions/v2rs"
	COMPLETE=zsh v2rs | install -Dm644 /dev/stdin "$pkgdir/usr/share/zsh/site-functions/_v2rs"
	COMPLETE=fish v2rs | install -Dm644 /dev/stdin "$pkgdir/usr/share/fish/vendor_completions.d/v2rs.fish"
}
