# Generated from Awtarchy's upstream packaging template.
# Maintainer: dillacorn
pkgname=awtarchy
pkgver=4.8.7
pkgrel=1
pkgdesc='Desktop management and AUR security tools'
arch=('any')
url='https://github.com/dillacorn/awtarchy'
license=('MIT')
depends=('bash' 'python' 'curl' 'pacman')
optdepends=('aur-scanner: local AUR scanning and protected installation')
source=("$pkgname-$pkgver.tar.gz::https://github.com/dillacorn/awtarchy/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('c78de64b570e89a7902803f81e8688457c2e225a68e12022b7947a8499b6615f')

package() {
  cd "$srcdir/$pkgname-$pkgver"
  install -Dm755 packaging/aur/standalone.py "$pkgdir/usr/lib/awtarchy/standalone.py"
  install -Dm644 local/share/awtarchy/awtarchy-vaur.py "$pkgdir/usr/lib/awtarchy/awtarchy-vaur.py"
  install -Dm755 packaging/aur/menu.sh "$pkgdir/usr/lib/awtarchy/menu.sh"
  python3 packaging/aur/export-menu.py local/bin/awtarchy "$srcdir/menu-ui.sh"
  install -Dm644 "$srcdir/menu-ui.sh" "$pkgdir/usr/lib/awtarchy/menu-ui.sh"
  printf '%s\n' "$pkgver-$pkgrel" > "$pkgdir/usr/lib/awtarchy/standalone-version"
  install -dm755 "$pkgdir/usr/bin"
  ln -s ../lib/awtarchy/standalone.py "$pkgdir/usr/bin/awtarchy-aur"
  ln -s awtarchy-aur "$pkgdir/usr/bin/awtarchy"
  install -Dm644 packaging/aur/awtarchy-aur.desktop "$pkgdir/usr/share/applications/awtarchy-aur.desktop"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/awtarchy/LICENSE"
  install -Dm644 docs/AUR_PACKAGING.md "$pkgdir/usr/share/doc/awtarchy/AUR_PACKAGING.md"
}
