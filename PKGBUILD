pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4943.g2f3114d
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4943.g2f3114d-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4943.g2f3114d/opencode-rune-git-0.0.0.dev.r4943.g2f3114d-1-x86_64.pkg.tar.zst")
sha256sums=('54cfb4589e5d49a7e2dd4ef2ffbadb05249e105e39b9cb72eafc99ef067b37ba')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4943.g2f3114d-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
