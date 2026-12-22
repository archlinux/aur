# Maintainer: 0byte
pkgname=aurwarden
pkgver=1.6.0
pkgrel=1
pkgdesc="paru frontend: Claude reviews AUR packages for malware and checks the Arch news before upgrades"
arch=('any')
url="https://github.com/refsada/aurwarden"
license=('MIT')
depends=('python' 'paru' 'git' 'pacman')
optdepends=('claude-code: Claude CLI used for the review (required unless installed another way)'
            'fzf: interactive selection for "aurwarden search"')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('c20c222a44b5342f7190a798f92dec209b679b1dbf36161ff363ff5677cea21f')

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
