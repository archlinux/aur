pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3888.gafd493f
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3888.gafd493f-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3888.gafd493f/opencode-rune-git-0.0.0.dev.r3888.gafd493f-1-x86_64.pkg.tar.zst")
sha256sums=('3b10e1f901c7fadd62455c8fc1cdada00fafb974f1c786f82947e5502a52d7c7')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3888.gafd493f-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
