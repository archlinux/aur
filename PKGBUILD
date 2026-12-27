# Maintainer: ItzTas <ts.aur@imts.aleeas.com>

pkgname=coxia
pkgver=0.1.0
pkgrel=1
pkgdesc='Brings up development environments that span several repositories, configured in Lua'
arch=('x86_64' 'aarch64')
url='https://github.com/ItzTas/coxia'
license=('MIT')
depends=('gcc-libs' 'git' 'glibc')
makedepends=('cargo' 'cmake')
optdepends=('docker-compose: run services in containers'
	'tmux: run processes in tmux windows')
options=('!lto' '!debug')
_releases='https://github.com/ItzTas/coxia/releases/download'
_tag=v0.1.0
_srcdir="$pkgname-$pkgver"
source=("$pkgname-$pkgver.tar.gz::$_releases/$_tag/$pkgname-$pkgver-src.tar.gz")
sha256sums=('10f1662cf5d48c64994f4bf0af87ad01b450fca157393da1756f4302b2b91bc8')

prepare() {
	cd "$_srcdir"
	export RUSTUP_TOOLCHAIN=stable
	cargo fetch --locked --target "$(rustc -vV | sed -n 's/^host: //p')"
}

build() {
	cd "$_srcdir"
	export RUSTUP_TOOLCHAIN=stable
	export CARGO_TARGET_DIR=target
	cargo build --frozen --release
}

package() {
	cd "$_srcdir"
	install -Dm0755 target/release/coxia "$pkgdir/usr/bin/coxia"
	install -Dm0644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
	install -Dm0644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
	install -Dm0644 -t "$pkgdir/usr/share/doc/$pkgname/docs" docs/*.md

	install -d "$pkgdir/usr/share/bash-completion/completions"
	install -d "$pkgdir/usr/share/zsh/site-functions"
	install -d "$pkgdir/usr/share/fish/vendor_completions.d"

	target/release/coxia completions bash >"$pkgdir/usr/share/bash-completion/completions/coxia"
	target/release/coxia completions zsh >"$pkgdir/usr/share/zsh/site-functions/_coxia"
	target/release/coxia completions fish >"$pkgdir/usr/share/fish/vendor_completions.d/coxia.fish"
}
