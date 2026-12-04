# Maintainer: Lukas Spiss <lukas.spiss@outlook.de>

pkgname=mockoon-bin
pkgver=9.11.0
pkgrel=1
pkgdesc="Mockoon is the easiest and quickest way to run mock APIs locally."
arch=('x86_64' 'aarch64')
url="https://mockoon.com/"
license=('MIT')
groups=('base-devel')
depends=()
source_x86_64=('https://github.com/mockoon/mockoon/releases/download/v9.11.0/mockoon-9.11.0.amd64.deb')
source_aarch64=('https://github.com/mockoon/mockoon/releases/download/v9.11.0/mockoon-9.11.0.arm64.deb')
md5sums_x86_64=('4c0a38a78586aa96a81b179b9a293e24')
md5sums_aarch64=('be3ef1ec405524fa6f02057e8b1fbed7')

package() {
	install -dm755 "${pkgdir}"/usr/bin/
   	cd "$srcdir/"
	tar -xf data.tar.xz -C "${pkgdir}"

	ln -s /opt/Mockoon/mockoon "${pkgdir}"/usr/bin/mockoon
}