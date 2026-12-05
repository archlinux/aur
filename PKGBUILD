# Maintainer: Archion <archion11@proton.me>
pkgname=goboscript-git
pkgver=v3.2.1.r580.3d82fe2
pkgrel=1
pkgdesc="goboscript is the Scratch compiler"
arch=('x86_64')
url="https://github.com/aspizu/goboscript"
license=('MIT')
groups=()
depends=()
makedepends=('git' 'rust')
provides=("${pkgname%-git}")
conflicts=("${pkgname%-git}")
replaces=()
backup=()
options=()
install=
source=("$pkgname::git+https://github.com/aspizu/goboscript.git")
noextract=()
sha256sums=('SKIP')

pkgver() {
	cd "$srcdir/$pkgname"
	printf "%s" "$(git describe --long | sed 's/\([^-]*-\)g/r\1/;s/-/./g')"
}

build() {
	cd "$srcdir/$pkgname"
	cargo build --release
}

package() {
	cd "$srcdir/$pkgname"
	install -Dm755 "target/release/${pkgname%-git}" "$pkgdir/usr/bin/goboscript"
}
