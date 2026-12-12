pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4853.g1607327
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4853.g1607327-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4853.g1607327/opencode-rune-git-0.0.0.dev.r4853.g1607327-1-x86_64.pkg.tar.zst")
sha256sums=('76b2baabdb7b6fb4fd243cbad3b39ca0673c4eadcb38c315de634e1ef418a5a4')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4853.g1607327-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
