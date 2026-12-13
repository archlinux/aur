# Maintainer: Amaan Hashmi-Ubhi <amaanhub at protonmail dot com>

pkgname=ovhcloud-cli-bin
_pkgname=ovhcloud
pkgver=0.17.2
pkgrel=1
pkgdesc="ovhcloud is a single, unified command‑line interface for managing OVHCloud"
arch=('x86_64')
url="https://github.com/ovh/ovhcloud-cli"
license=('Apache-2.0')
source=("$url/releases/download/v$pkgver/ovhcloud-cli_Linux_x86_64.tar.gz")
sha512sums=('55fe98a2b3b0879f4b2d19e515e48f74d4603a713b9d4b4a4ba39e5300d02b6242a82176e6a52d8947f91cd4d23e2ef32da0bf63c43e86ef278c06739656b253')

package(){
	install -Dm755 "$srcdir"/"$_pkgname" "$pkgdir"/usr/bin/"$_pkgname"
}
