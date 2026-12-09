pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3952.ge519e32
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3952.ge519e32-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3952.ge519e32/opencode-rune-git-0.0.0.dev.r3952.ge519e32-1-x86_64.pkg.tar.zst")
sha256sums=('bab813f7f647195701b044b1df9bd24edc7472d310fc704639e295fa99371f5e')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3952.ge519e32-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
