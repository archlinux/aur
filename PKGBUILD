# Maintainer: callmetango
# Contributor:Antonio Rojas <arojas@archlinux.org>

pkgname=sonic-frameworks-keyring-pam
pkgver=6.8.4
pkgrel=1
pkgdesc='SonicDE keyring PAM integration'
arch=('x86_64')
url='https://github.com/Sonic-DE/sonic-frameworks-keyring-pam'
license=('LGPL-2.0-or-later')
depends=(
	'glibc'
	'libgcrypt'
	'pam'
	'sh'
	'socat'
	'sonic-frameworks-keyring'
)
makedepends=('sonic-frameworks-cmake-modules')
provides=('kwallet-pam')
conflicts=('kwallet-pam')
groups=('sonicde')
source=("$pkgname-$pkgver.tar.gz::${url}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('d1123f4d27a1a686a6636c5524d503884a8cca2861287fa24136bcf5f61cf0d2')

build() {
	cmake -B build -S "$pkgname-$pkgver"
	cmake --build build
}

package() {
	DESTDIR="$pkgdir" cmake --install build
}
