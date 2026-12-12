pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4761.g781a802
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4762.gf037c8b-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4761.g781a802/opencode-rune-git-0.0.0.dev.r4762.gf037c8b-1-x86_64.pkg.tar.zst")
sha256sums=('e17471bac84d3be999e649bc86bbacbcd11c12f348b2a8fcedd853a68eef4384')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4762.gf037c8b-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
