# Maintainer: hyperpuncher

pkgname=rift-clipboard-git
pkgver=r0
pkgrel=1
pkgdesc='Lightweight multi-format clipboard manager for Wayland'
arch=('x86_64' 'aarch64')
url='https://github.com/hyperpuncher/rift'
license=('MIT')
depends=('glibc')
makedepends=('git' 'odin>=dev_2026_12')
install=rift.install
provides=("rift-clipboard=$pkgver" "rift=$pkgver")
conflicts=('rift-clipboard' 'rift')
options=('!debug')
source=("rift::git+$url.git#branch=main")
sha256sums=('SKIP')

pkgver() {
	cd "$srcdir/rift" || return 1
	local _version
	if _version=$(git describe --tags --long --match 'v[0-9]*' --abbrev=7 2>/dev/null); then
		printf '%s\n' "${_version#v}" | sed 's/-/.r/;s/-/./g'
	else
		printf 'r%s.g%s\n' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
	fi
}

build() {
	cd "$srcdir/rift" || return 1
	mkdir -p build
	odin build src -out:build/rift -o:speed -source-code-locations:filename -no-rpath -extra-linker-flags:"-s" -define:RIFT_VERSION="$pkgver"
}

check() {
	cd "$srcdir/rift" || return 1
	mkdir -p build
	odin test src -out:build/rift-test -define:ODIN_TEST_FAIL_ON_BAD_MEMORY=true
}

package() {
	cd "$srcdir/rift" || return 1
	install -Dm755 build/rift "$pkgdir/usr/bin/rift"
	install -Dm644 packaging/systemd/rift.service "$pkgdir/usr/lib/systemd/user/rift.service"
	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
	install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
