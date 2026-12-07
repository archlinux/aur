# Maintainer: orb1n
pkgname=deepl-cli
pkgver=2.0.0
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
sha256sums=('03b38f87e717aa1691ef8d2dcb0497a41d8887dddb1b4461dc77e9ade734c195')

build() {
	cd "$srcdir"/deepl-cli-$pkgver/
    npm install
    npm run build
}

package() {
    cd "$srcdir"/deepl-cli-$pkgver/
    npm install --global --install-links --prefix "$pkgdir"/usr
}
