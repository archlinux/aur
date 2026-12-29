pkgname=moli-git
pkgver=1.1.38.8569.ga89afb392f
pkgrel=1
pkgdesc="Best headless browser for AI agents. Lite, Fast, High-Compatibility."
arch=('x86_64' 'i686' 'aarch64')
url="https://github.com/lexmount/moli"
license=('MIT' 'APACHE')
depends=('libpng' 'brotli' 'bzip2' 'expat' 'freetype2' 'fontconfig')
makedepends=('cargo' 'cmake' 'git')
optdepends=()
provides=('moli')
conflicts=('moli')
source=($pkgname::git+https://github.com/lexmount/moli '001-cargo_config.patch')
sha256sums=('SKIP' '08fbe634b295fa074b157a4828e0c24b1b8ef5392f22732c09891306ef2437cd')
options=(!lto)

prepare() {
	patch -d "$pkgname" -Np1 -i "$srcdir/001-cargo_config.patch"
}

pkgver() {
	cd $pkgname/moli
	echo $(grep '^version =' Cargo.toml|head -n1|cut -d\" -f2).$(git rev-list --count HEAD).g$(git describe --always)
}

build() {
	cd $pkgname/moli
	unset RUSTFLAGS
	cargo +nightly build --release
}

package() {
	cd $pkgname
	install -D -m755 "$srcdir/$pkgname/target/release/moli" "$pkgdir/usr/bin/moli"
	install -d "$pkgdir/usr/share/doc/moli"
	cp -a "$srcdir/$pkgname/skills" "$pkgdir/usr/share/doc/moli/skills"
}
