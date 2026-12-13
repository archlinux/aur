# Maintainer: tiziodcaio
# Contributor: David Parrish <daveparrish@tutanota.com>

# shellcheck disable=SC2034,SC2164,SC2154

pkgname=lando-bin
pkgver=3.26.9
pkgrel=2
pkgdesc="A free, open source, cross-platform, local development environment and DevOps tool built on Docker container technology"
arch=('x86_64')
url="https://docs.lando.dev/"
license=('GPL')
depends=('docker' 'docker-compose' 'libxcrypt-compat')
source_x86_64=("$pkgname-$pkgver::https://github.com/lando/core/releases/download/v$pkgver/lando-linux-x64-v$pkgver")
sha256sums_x86_64=('7a868b71efffb1f8ecc5cc3377bcbeea9926618a082c5138ba19803b9bba5011')
install=$pkgname.install
conflicts=("lando")
provides=("lando")

# strip breaks executable
options=(!strip)

package(){
    install -D -m 755 "$srcdir/lando-bin-$pkgver" "$pkgdir/usr/bin/lando"
}
