pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3828.gcfe4b0d
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3829.g302c774-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3828.gcfe4b0d/opencode-rune-git-0.0.0.dev.r3829.g302c774-1-x86_64.pkg.tar.zst")
sha256sums=('9046992e4b8a4bd9a43343342e336fe01781fd47dd4f0ce4dff7b58b441abf92')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3829.g302c774-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
