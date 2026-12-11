pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4711.g9cd7400
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4711.g9cd7400-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4711.g9cd7400/opencode-rune-git-0.0.0.dev.r4711.g9cd7400-1-x86_64.pkg.tar.zst")
sha256sums=('5f140d82934421e022bdcebfc97123c6aa3523841477f8a98333beef52f576e5')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4711.g9cd7400-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
