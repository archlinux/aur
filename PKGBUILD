# Maintainer: Vendetta1871 <conqueror.v.v.v.v.v@gmail.com>

pkgname=btop-swap
_pkgname=btop
pkgver=1.4.8.r22.gbb4cd01
pkgrel=2
_commit=bb4cd01ec62887fb9a27dcca4bb93ef241b7a901
pkgdesc='A monitor of system resources (btop) with zram shown separately from disk swap'
arch=(x86_64)
url="https://github.com/Vendetta1871/btop-swap"
license=(Apache-2.0)
depends=(glibc
         hicolor-icon-theme
         libgcc
         libstdc++)
makedepends=(lowdown
             rocm-smi-lib)
optdepends=('rocm-smi-lib: AMD GPU support')
provides=("$_pkgname=${pkgver%%.r*}")
conflicts=("$_pkgname")
_archive="$pkgname-$_commit"
source=("$_archive.tar.gz::$url/archive/$_commit.tar.gz")
sha256sums=('f8c5039b08783401ebee7b22932911f01e5146bfa984db8db6b2450991b7aae3')

build() {
	cd "$_archive"
	make all GIT_COMMIT="${_commit::7}"
}

package() {
	cd "$_archive"
	make DESTDIR="$pkgdir" PREFIX=/usr install
	make DESTDIR="$pkgdir" PREFIX=/usr setcap
}
