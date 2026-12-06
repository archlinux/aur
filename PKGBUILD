# Maintainer: NorthWestWind <nw@northwestw.in>
_pkgname=toast
pkgname=rhmodding-toast-git
pkgver=0.9.r14.gfc27f84
pkgrel=1
pkgdesc="The ultimate cellanim modding tool for Rhythm Heaven Fever and Rhythm Heaven Megamix"
arch=("i686" "x86_64")
url="https://github.com/rhmodding/toast"
license=('GPL3')
depends=("glew")
makedepends=("cmake")
source=(
	"$_pkgname::git+$url.git"
	"$_pkgname.desktop"
)
sha256sums=(
	"SKIP"
	"026daf1fabeeac2c7e700e86a2e6db390292b24211b07a6fc4aaa9220c902d17"
)

pkgver() {
  cd "$_pkgname"
  git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
	cd "$srcdir/$_pkgname"
	git submodule init
	git submodule update
}

build() {
	cd "$srcdir/$_pkgname"
	mkdir -p build
	cmake -B build
	export CMAKE_BUILD_PARALLEL_LEVEL=$(nproc)
	cmake --build build
}

package() {
  install -Dm755 "$srcdir/$_pkgname/build/$_pkgname" "$pkgdir/usr/bin/toast-rh" # toast was taken by gsm
  install -Dm755 "$srcdir/$_pkgname/.github/img/$_pkgname.png" "$pkgdir/usr/share/icons/hicolor/512x512/apps/$_pkgname.png"
  install -Dm644 "$srcdir/$_pkgname.desktop" "$pkgdir/usr/share/applications/$_pkgname.desktop"
}
