# Maintainer: orb1n
pkgname=deepl-cli
pkgver=2.1.4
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
sha256sums=('3e2c941df38ec56a00d97e38bfd87f0f80bf721f2bd12af179d14ebd53df5b61')

build() {
	cd "$srcdir"/deepl-cli-$pkgver/
    npm install
    npm run build
}

package() {
    cd "$srcdir"/deepl-cli-$pkgver/
    npm install --global --install-links --prefix "$pkgdir"/usr
}
