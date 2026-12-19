# Maintainer: TheElevatedOne <adam.mlady@elevated.ovh>

pkgname=cc-manager-bin
_pkgname=cc-manager
pkgver=0.1.0
pkgrel=1
pkgdesc='Terminal dashboard that runs all your Claude Code sessions in one terminal, hosted by tmux (prebuilt)'
arch=('x86_64')
url='https://github.com/TheElevatedOne/cc-manager'
license=('GPL-3.0-or-later')
depends=(
  'gcc-libs'
  'glibc'
  'tmux'
)
optdepends=(
  'claude-code: the program whose sessions are managed, if not installed another way'
)
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
# Built and stripped on Arch Linux by the upstream release workflow. Tags have no "v".
options=('!debug' '!strip')
source=("$_pkgname-$pkgver-linux-x86_64.tar.gz::$url/releases/download/$pkgver/$_pkgname-$pkgver-linux-x86_64.tar.gz")
sha256sums=('97150bb63c99f64b02aef5a0b85bcad1c10dbc09aa486b93e7083cffeb7dd863')

package() {
  cd "$_pkgname-$pkgver-linux-$CARCH"
  install -d "$pkgdir/usr"
  cp -a bin share "$pkgdir/usr/"
  install -Dm644 README.md CHANGELOG.md -t "$pkgdir/usr/share/doc/$_pkgname"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
