# Maintainer: hyperpuncher
pkgname=yoink-git
pkgver=0.1.0.r0.g0000000
pkgrel=1
pkgdesc='url > md cli'
arch=('x86_64' 'aarch64')
url='https://github.com/hyperpuncher/yoink'
license=('MIT')
depends=('curl' 'glibc')
provides=("yoink=$pkgver")
conflicts=('yoink')
makedepends=('git' 'just' 'odin>=dev_2026_12')
options=('!debug')
source=("yoink::git+$url.git#branch=main")
sha256sums=('SKIP')

pkgver() {
	cd "$srcdir/yoink"
	local _version
	if _version=$(git describe --tags --long --match 'v[0-9]*' --abbrev=7 2>/dev/null); then
		printf '%s\n' "${_version#v}" | sed 's/-/.r/;s/-/./g'
	else
		printf 'r%s.g%s\n' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
	fi
}

build() {
	cd "$srcdir/yoink"
	just build release
}

package() {
	cd "$srcdir/yoink"
	install -Dm755 build/yoink "$pkgdir/usr/bin/yoink"
	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
