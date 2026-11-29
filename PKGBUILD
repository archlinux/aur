# Maintainer: Patrick Northon <northon_patrick3@yahoo.ca>

_pkgname='libretro-n64emu'
pkgname=${_pkgname}-git
provides=(${_pkgname})
conflicts=(${_pkgname})
groups=('libretro')
pkgver=r150.510ab1a
pkgrel=1
pkgdesc='N64 emulator for libretro.'
url='https://github.com/mlcodewerks/n64emu'
license=('BSD-3-Clause')
depends=('libretro-core-info')
makedepends=('git')
arch=('x86_64' 'i686' 'aarch64' 'armv7h')
sha256sums=('SKIP')
source=("git+${url}.git")

_srcdir='n64emu'

pkgver() {
	cd "${_srcdir}"
	( set -o pipefail
		git describe --abbrev=7 --long 2>/dev/null | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g' ||
		printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
	)
}

build() {
	cd "$_srcdir"
	make
}

package() {
	cd "$_srcdir"
	install -Dm755 'n64emu_libretro.so' -t "${pkgdir}/usr/lib/libretro"
	install -Dm644 'n64emu_libretro.info' -t "${pkgdir}/usr/share/libretro/info"
}
