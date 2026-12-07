pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3810.g606f6f0
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3810.g606f6f0-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3810.g606f6f0/opencode-rune-git-0.0.0.dev.r3810.g606f6f0-1-x86_64.pkg.tar.zst")
sha256sums=('be9f54a2ebeacb2d4351beed912cb10977bce575b87a9cc608042ced60525c58')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3810.g606f6f0-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
