# Maintainer: Luis Martinez <aur at lmartinez dot dev>
# Contributor: Frederik Schwan <freswa at archlinux dot org>

pkgname=slk-bin
_pkgname="${pkgname%-bin}"
pkgver=0.69.0
pkgrel=1
pkgdesc='A blazingly fast Slack TUI'
arch=(x86_64 aarch64)
url='https://github.com/gammons/slk'
license=(MIT)
depends=(glibc)
source_x86_64=("$pkgname-$pkgver-x86_64.tar.gz::$url/releases/download/v$pkgver/${_pkgname}_${pkgver}_linux_x86_64.tar.gz")
source_aarch64=("$pkgname-$pkgver-aarch64.tar.gz::$url/releases/download/v$pkgver/${_pkgname}_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('ca16a268e9398ca2b8ea67ca4131b048a7c4101c2f4eb8e0f61fa9a4a74ff856')
sha256sums_aarch64=('a15a6643e21472d7897017311d39b99ad0dd5506b27146e32cd41a38e44df269')

package() {
    install -Dm755 "$_pkgname" -t "$pkgdir/usr/bin/"
    install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname/"
    install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
