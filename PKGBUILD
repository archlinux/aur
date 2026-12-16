# Maintainer: Pablo Palazon <git@ppalazon.dev>

pkgname=openappa-bin
pkgver=0.49.0
pkgrel=1
pkgdesc="Deterministic guardrails for AI agents (OpenAPPA CLI)"
arch=('x86_64' 'aarch64')
url="https://github.com/archestra-ai/OpenAPPA"
license=('MIT')
depends=('glibc' 'gcc-libs')
provides=('openappa')
conflicts=('openappa' 'appa')
options=('!strip' '!debug')
source=("$pkgname-$pkgver-LICENSE.md::https://raw.githubusercontent.com/archestra-ai/OpenAPPA/v$pkgver/LICENSE.md")
source_x86_64=("appa-$pkgver-x86_64.tar.gz::$url/releases/download/v$pkgver/appa-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("appa-$pkgver-aarch64.tar.gz::$url/releases/download/v$pkgver/appa-aarch64-unknown-linux-gnu.tar.gz")
sha256sums=('4d699db022022acf51f959343e444444c98f0e3adc89e954489092981e1fd55a')
sha256sums_x86_64=('a78e877650a836f85173eba57d9dc26aa3e9a6090a154863664a410ff8fd92e5')
sha256sums_aarch64=('4f6ce6e29e6ac836fce193d6c6ab4c242efc214eb2d1b870ab556d06dfb9c181')

check() {
	./appa --version | grep -Fx "appa $pkgver"
}

package() {
	install -Dm755 appa "$pkgdir/usr/bin/appa"
	install -Dm644 "$pkgname-$pkgver-LICENSE.md" "$pkgdir/usr/share/licenses/$pkgname/LICENSE.md"
}
