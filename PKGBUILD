pkgname=moli-git
pkgver=1.1.28.4427.g5e07aa3fda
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
sha256sums=('SKIP' '3fbf48fa5fd823d9b0c9639def8f3d9b47e1e5bb01ed188f15945bfa76721571')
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
	cargo build --release
}

package() {
	cd $pkgname
	install -D -m755 "$srcdir/$pkgname/target/release/moli" "$pkgdir/usr/bin/moli"
	install -d "$pkgdir/usr/share/doc/moli"
	cp -a "$srcdir/$pkgname/skills" "$pkgdir/usr/share/doc/moli/skills"
}
