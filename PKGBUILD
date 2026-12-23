# Maintainer: Patrick Bergner <aur-contact@rldn.de>
pkgname=jrp-bin
pkgver=1.6.0
pkgrel=1
pkgdesc='JSON formatter that lays out a document by the shape of the data'
arch=('x86_64' 'aarch64')
url='https://github.com/patrickbergner/json-really-pretty-cli'
license=('MIT')
provides=("jrp=$pkgver")
conflicts=('jrp')
# The release binaries are already stripped (-s -w); install them unchanged
options=('!strip' '!debug')
source_x86_64=("$url/releases/download/v$pkgver/jrp-$pkgver-linux-amd64.zip")
source_aarch64=("$url/releases/download/v$pkgver/jrp-$pkgver-linux-arm64.zip")
sha256sums_x86_64=('53cf3e51bd679919060550ba5e17438a566d77e8c61b7863b88ea9add5717b52')
sha256sums_aarch64=('41bdc4b1eb556a00942c1f3ac5301b210ab8a26193d4af91149b7070e5753b87')

package() {
    cd "jrp-$pkgver"
    install -Dm755 jrp -t "$pkgdir/usr/bin"
    install -Dm644 readme.txt -t "$pkgdir/usr/share/doc/$pkgname"
    install -Dm644 LICENSE LICENSES-third-party.txt -t "$pkgdir/usr/share/licenses/$pkgname"
}
