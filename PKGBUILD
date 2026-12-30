# Maintainer: Luis Martinez <aur at lmartinez dot dev>
# Contributor: Frederik Schwan <freswa at archlinux dot org>

pkgname=slk-bin
_pkgname="${pkgname%-bin}"
pkgver=0.70.1
pkgrel=1
pkgdesc='A blazingly fast Slack TUI'
arch=(x86_64 aarch64)
url='https://github.com/gammons/slk'
license=(MIT)
depends=(glibc)
source_x86_64=("$pkgname-$pkgver-x86_64.tar.gz::$url/releases/download/v$pkgver/${_pkgname}_${pkgver}_linux_x86_64.tar.gz")
source_aarch64=("$pkgname-$pkgver-aarch64.tar.gz::$url/releases/download/v$pkgver/${_pkgname}_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('45fb8f1360089f0beed1c457b5951d353edacc95b388267e038a0ee8b94ea3b9')
sha256sums_aarch64=('5bfd949a98e031544e0946c2c0a921d8c398b80b7ac587b0b04fd172afc97ebf')

package() {
    install -Dm755 "$_pkgname" -t "$pkgdir/usr/bin/"
    install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname/"
    install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
