# Maintainer: Luis Martinez <aur at lmartinez dot dev>
# Contributor: Frederik Schwan <freswa at archlinux dot org>

pkgname=slk-bin
_pkgname="${pkgname%-bin}"
pkgver=0.68.1
pkgrel=1
pkgdesc='A blazingly fast Slack TUI'
arch=(x86_64 aarch64)
url='https://github.com/gammons/slk'
license=(MIT)
depends=(glibc)
source_x86_64=("$pkgname-$pkgver-x86_64.tar.gz::$url/releases/download/v$pkgver/${_pkgname}_${pkgver}_linux_x86_64.tar.gz")
source_aarch64=("$pkgname-$pkgver-aarch64.tar.gz::$url/releases/download/v$pkgver/${_pkgname}_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('3f92ce9f0070480a7393057ece4698af6e4c636102f288bb907509fc9192a27b')
sha256sums_aarch64=('61832a82f20eb34fdfac1157d88bbe61681139a6c40e4f7492f86b6449b79eb5')

package() {
    install -Dm755 "$_pkgname" -t "$pkgdir/usr/bin/"
    install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname/"
    install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
