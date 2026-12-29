# Maintainer: 0byte
pkgname=aurwarden
pkgver=1.7.0
pkgrel=1
pkgdesc="paru frontend: Claude reviews AUR packages for malware and checks the Arch news before upgrades"
arch=('any')
url="https://github.com/refsada/aurwarden"
license=('MIT')
depends=('python' 'paru' 'git' 'pacman')
optdepends=('claude-code: Claude CLI used for the review (required unless installed another way)'
            'fzf: interactive selection for "aurwarden search"')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('c1054700e72d334821df6c3a09b8856cbca40a77ea4807d6a91a3b5ab1a25717')

check() {
  cd "$pkgname-$pkgver"
  python -m unittest discover tests
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 aurwarden "$pkgdir/usr/bin/aurwarden"
  install -Dm644 README.md README.de.md -t "$pkgdir/usr/share/doc/$pkgname/"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
