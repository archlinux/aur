# Maintainer: gimgiwer <gimgiwer@gmail.com>
pkgname=codex-desktop-patcher-git
pkgver=2026.12.19.r0.ga1c5a21
pkgrel=1
pkgdesc='ASAR patcher for Linux Codex Desktop (latest git revision)'
arch=('any')
url='https://github.com/gimgiwer/codex-desktop-patcher'
license=('GPL-3.0-or-later')
provides=('codex-desktop-patcher')
conflicts=('codex-desktop-patcher' 'codex-desktop-patcher-bin')
depends=('python')
optdepends=('chatgpt-desktop: target Codex Desktop installation')
source=("$pkgname::git+https://github.com/gimgiwer/codex-desktop-patcher.git")
sha256sums=('SKIP')

pkgver() {
  cd "$srcdir/$pkgname"
  git describe --long --tags --abbrev=7 | sed -E 's/^v//; s/([^-]+)-([0-9]+)-g/\1.r\2.g/'
}

package() {
  cd "$srcdir/$pkgname"
  install -Dm 0755 codex-desktop-patcher "$pkgdir/usr/bin/codex-desktop-patcher"
  install -Dm 0644 hooks/95-codex-desktop-patcher.hook "$pkgdir/usr/share/libalpm/hooks/95-codex-desktop-patcher.hook"
  sed -i 's|^Exec = /usr/local/bin/codex-desktop-patcher|Exec = /usr/bin/codex-desktop-patcher|' \
    "$pkgdir/usr/share/libalpm/hooks/95-codex-desktop-patcher.hook"
  install -Dm 0644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
