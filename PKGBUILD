pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3790.gdc35f0e
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3790.gdc35f0e-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3790.gdc35f0e/opencode-rune-git-0.0.0.dev.r3790.gdc35f0e-1-x86_64.pkg.tar.zst")
sha256sums=('5679c2516a1decf56f067db0b0a2fc0ed46e100ee2734dd31ad727ac774a1e48')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3790.gdc35f0e-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
