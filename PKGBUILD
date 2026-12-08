# Maintainer: ajsem <https://github.com/ajsem1337>
pkgname=package-menu-bin
_pkgname=package-menu
pkgver=2.1.0
pkgrel=1
pkgdesc='TUI for managing Arch Linux system packages (prebuilt binary)'
arch=('x86_64')
url='https://github.com/ajsem1337/package-menu'
license=('MIT')
depends=('gcc-libs' 'glibc' 'pacman' 'sudo')
optdepends=('downgrade: restore package versions from local caches'
            'traur: check AUR packages before they are built'
            'xdg-utils: open VirusTotal reports')
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
options=('!strip' '!debug')
source_x86_64=("$_pkgname-$pkgver-x86_64-linux.tar.gz::$url/releases/download/v$pkgver/$_pkgname-$pkgver-x86_64-linux.tar.gz")
# The value in the release's SHA256SUMS.
sha256sums_x86_64=('816f27aaec0dec3e180020565ef04740876c8e7ab07076aedd83f5f5aa3fc068')

package() {
  cd "$_pkgname-$pkgver-x86_64-linux"
  install -Dm755 package-menu "$pkgdir/usr/bin/package-menu"
  install -dm755 "$pkgdir/usr/share/package-menu"
  # The makepkg gate for yay is the same program under another name.
  ln -s ../../bin/package-menu "$pkgdir/usr/share/package-menu/makepkg-wrapper"
  install -Dm644 LICENSE LICENSE-OMARCHY -t "$pkgdir/usr/share/licenses/$pkgname"
}
