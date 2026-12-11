# Maintainer: Patrick Bergner <aur-contact@rldn.de>
pkgname=pit-bin
pkgver=2.16.0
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
sha256sums_x86_64=('9c0c82f64cb38422bc978e4880f90dc50e5a5c3b5bb93f9d304d3d0986d51785')
sha256sums_aarch64=('2494c5262b857bce6b877afe49819051eeda8b7da220c2b1513bbf6e0293350c')

package() {
    cd "pit-$pkgver"
    install -Dm755 pit -t "$pkgdir/usr/bin"
    install -Dm644 readme.txt -t "$pkgdir/usr/share/doc/$pkgname"
    install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
