# Maintainer: hyperpuncher
pkgname=leantube-git
pkgver=r0
pkgrel=1
pkgdesc='lightweight native YouTube client for TV and desktop'
arch=('x86_64' 'aarch64')
url='https://github.com/hyperpuncher/leantube'
license=('MIT AND Zlib AND ISC AND OFL-1.1')
depends=('curl' 'glibc' 'hicolor-icon-theme' 'mpv' 'sdl3' 'sdl3_image'
	'sdl3_ttf' 'zlib')
provides=("leantube=$pkgver")
conflicts=('leantube')
makedepends=('git' 'jq' 'just' 'odin>=dev_2026_12')
options=('!debug')
source=("leantube::git+$url.git#branch=main")
sha256sums=('SKIP')

pkgver() {
	cd "$srcdir/leantube" || return 1
	local _version
	if _version=$(git describe --tags --long --match 'v[0-9]*' --abbrev=7 2>/dev/null); then
		printf '%s\n' "${_version#v}" | sed 's/-/.r/;s/-/./g'
	else
		printf 'r%s.g%s\n' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
	fi
}

build() {
	cd "$srcdir/leantube" || return 1
	just build linux release
}

package() {
	cd "$srcdir/leantube" || return 1
	sh packaging/linux/install.sh "$pkgdir" "$pkgname"
}
