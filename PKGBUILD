pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3776.g0169356
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3776.g0169356-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3776.g0169356/opencode-rune-git-0.0.0.dev.r3776.g0169356-1-x86_64.pkg.tar.zst")
sha256sums=('244b44756a47163f02c0523f0e1fe4dd3afab476387770a35b7a16480b108ae5')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3776.g0169356-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
