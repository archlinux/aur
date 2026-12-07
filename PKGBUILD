pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3808.g2dc8def
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3808.g2dc8def-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3808.g2dc8def/opencode-rune-git-0.0.0.dev.r3808.g2dc8def-1-x86_64.pkg.tar.zst")
sha256sums=('0e5d7a8eef8cd9a2481f7547fc908dfbac7884450e173445ea936094deaf53c2')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3808.g2dc8def-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
