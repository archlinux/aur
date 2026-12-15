# Maintainer: Patrick Bergner <aur-contact@rldn.de>
pkgname=jrp-bin
pkgver=1.4.0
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
sha256sums_x86_64=('b7c3267d96d4db24b1d59bf0d0d39490ef1ea3bd906cb8ec96b7f37c46ada948')
sha256sums_aarch64=('c2cc84638b94fc0a03a43639c89d4abf7ddcaa8d43240f4e9637b98fb6cdd0bd')

package() {
    cd "jrp-$pkgver"
    install -Dm755 jrp -t "$pkgdir/usr/bin"
    install -Dm644 readme.txt -t "$pkgdir/usr/share/doc/$pkgname"
    install -Dm644 LICENSE LICENSES-third-party.txt -t "$pkgdir/usr/share/licenses/$pkgname"
}
