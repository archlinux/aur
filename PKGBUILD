# Maintainer: Patrick Bergner <aur-contact@rldn.de>
pkgname=pit-bin
pkgver=2.18.0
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
sha256sums_x86_64=('7f94c191d12093afe4ccc818a8570443d405b45752efee4dc552b2b9664aade3')
sha256sums_aarch64=('4188f098df2647d2c4e650de3eb697ce8dec09cefcb3d23634991139a00f154f')

package() {
    cd "pit-$pkgver"
    install -Dm755 pit -t "$pkgdir/usr/bin"
    install -Dm644 readme.txt -t "$pkgdir/usr/share/doc/$pkgname"
    install -Dm644 LICENSE LICENSES-third-party.txt -t "$pkgdir/usr/share/licenses/$pkgname"
}
