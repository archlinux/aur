pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4780.g7d60592
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4780.g7d60592-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4780.g7d60592/opencode-rune-git-0.0.0.dev.r4780.g7d60592-1-x86_64.pkg.tar.zst")
sha256sums=('f17d28562e5ed15ed464c43f90d4ba36c6bb0e87664c2b261de3fed92970fe0c')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4780.g7d60592-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
