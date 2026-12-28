# Maintainer: Henonicks <sawsawsa777 at gmail dot com>
# See also https://github.com/Henonicks/dpp-bin
#
# Contributor: Neko-Life <nekolife123579 at gmail dot com>
# See also https://github.com/Neko-Life-aur/dpp-bin
#
# Contributor: Jakub 'Eremiell' Marek <eremiell at eremiell dot net>
# See also https://github.com/eremiell-aur/dpp-bin
pkgname=dpp-bin
pkgver=10.1.7
pkgrel=1
pkgdesc="Lightweight and Scalable C++ Discord API Bot Library - binary version"
arch=('x86_64')
url="https://dpp.dev/"
license=('Apache-2.0')
depends=('glibc' 'libgcc' 'libstdc++' 'openssl' 'zlib' 'opus' 'nlohmann-json')
changelog="${pkgname}.changelog"
source=("https://raw.githubusercontent.com/Henonicks/dpp-bin/main/${pkgname%-bin}-${pkgver}-${pkgrel}-x86_64.pkg.tar.zst")
sha256sums=('d6363a35b226f67595ec1a8f46a3e84e1dcea6ad60ba3bcce4da2057b9092c4b')
validpgpkeys=('EDCEFB1FDAFFAC7952EED46F9927644B850BDD23')

package() {
	cd "${srcdir}"
	cp -a --reflink=auto "usr" "${pkgdir}/usr"
}
