pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4661.gf05251c
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4661.gf05251c-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4661.gf05251c/opencode-rune-git-0.0.0.dev.r4661.gf05251c-1-x86_64.pkg.tar.zst")
sha256sums=('5d392c24c8265699b79c41ef2efa60c7bbbff0c68cbbfeadf5d881922430c301')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4661.gf05251c-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
