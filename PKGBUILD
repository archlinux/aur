# Maintainer: orb1n
pkgname=deepl-cli
pkgver=2.1.1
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
sha256sums=('6ebf60e7e1e6319c70f9893f0208d4e4da947478317a6ee2656a2bde7b802474')

build() {
	cd "$srcdir"/deepl-cli-$pkgver/
    npm install
    npm run build
}

package() {
    cd "$srcdir"/deepl-cli-$pkgver/
    npm install --global --install-links --prefix "$pkgdir"/usr
}
