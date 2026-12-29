# Maintainer: orb1n
pkgname=deepl-cli
pkgver=2.1.2
pkgrel=1
pkgdesc="DeepL CLI is a comprehensive, developer-friendly command-line tool that integrates DeepL's powerful Translate, Write, and Voice APIs."
arch=(any)
url="https://github.com/DeepLcom/deepl-cli/"
license=('MIT')
depends=('nodejs' 'npm')
makedepends=('python3')
provides=("deepl")
conflicts=("deepl")
source=("deepl-cli-$pkgver.tar.gz::https://github.com/DeepLcom/deepl-cli/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('c18d2264e54468b6c9bd2ab7e62f95ece62b4ca544deceeba1580d27be0eb821')

build() {
	cd "$srcdir"/deepl-cli-$pkgver/
    npm install
    npm run build
}

package() {
    cd "$srcdir"/deepl-cli-$pkgver/
    npm install --global --install-links --prefix "$pkgdir"/usr
}
