pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3875.g9654509
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3875.g9654509-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3875.g9654509/opencode-rune-git-0.0.0.dev.r3875.g9654509-1-x86_64.pkg.tar.zst")
sha256sums=('7d6746234ee1936ae3bdbb9ef081486fb2bb64f22955c8dbbd6279975b99b27f')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3875.g9654509-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
