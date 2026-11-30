# Maintainer: Patrick Bergner <aur-contact@rldn.de>
pkgname=pit-bin
pkgver=2.14.0
pkgrel=1
pkgdesc='Work with a directory tree of several git repositories as if it were one'
arch=('x86_64' 'aarch64')
url='https://github.com/patrickbergner/pit'
license=('MIT')
depends=('git')
provides=("pit=$pkgver")
conflicts=('pit')
# The release binaries are already stripped (-s -w); install them unchanged
options=('!strip' '!debug')
source_x86_64=("$url/releases/download/v$pkgver/pit-$pkgver-linux-amd64.zip")
source_aarch64=("$url/releases/download/v$pkgver/pit-$pkgver-linux-arm64.zip")
sha256sums_x86_64=('2ae63a0495de58919c7b6dc7a1eb5c796684bb3905c7c10ae31d90bb1ddc8a30')
sha256sums_aarch64=('cb3e010c1e1f18bd70528e594a619b31336d849fafeb32077b842161bfed7d5f')

package() {
    cd "pit-$pkgver"
    install -Dm755 pit -t "$pkgdir/usr/bin"
    install -Dm644 readme.txt -t "$pkgdir/usr/share/doc/$pkgname"
    install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
