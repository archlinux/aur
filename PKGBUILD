# Maintainer: Caleb Maclennan <caleb@alerque.com>
pkgname=keet-bin
_pkgname=${pkgname%-bin}
pkgdesc='Peer-to-Peer encrypted text & video chat'
pkgver=4.28.3
pkgrel=1
arch=(x86_64)
url="https://keet.io"
license=('custom')
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
options=(!strip)
_archive="${_pkgname^}-$pkgver"
source=("$_archive.tar.gz::https://static.keet.io/downloads/$pkgver/Keet-x64.tar.gz")
sha256sums=('33563eecf27fc41c8f458a040950c271422a3b1cefc24bd6c7ad0e278d3fe22b')

package() {
	install -Dm0755 Keet.AppImage "$pkgdir/usr/bin/$_pkgname"
}
