pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3726.g68c1e75
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3726.g68c1e75-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3726.g68c1e75/opencode-rune-git-0.0.0.dev.r3726.g68c1e75-1-x86_64.pkg.tar.zst")
sha256sums=('ccfa5f15013c10235c51b8444ce5ff43e4a405c6590b768c74419d57f8647ec5')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3726.g68c1e75-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
