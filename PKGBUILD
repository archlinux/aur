pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4030.g53fbfe6
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4030.g53fbfe6-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4030.g53fbfe6/opencode-rune-git-0.0.0.dev.r4030.g53fbfe6-1-x86_64.pkg.tar.zst")
sha256sums=('3697be94735f91498e6e7d5fb834f1ba873b490a524d6164056be1edd50fbc48')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4030.g53fbfe6-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
