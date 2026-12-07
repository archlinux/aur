pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3830.g187243b
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3830.g187243b-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3830.g187243b/opencode-rune-git-0.0.0.dev.r3830.g187243b-1-x86_64.pkg.tar.zst")
sha256sums=('dd1d288fa07a6855d7627405a24c3722d7917b1cf88abbd90b8cc49ec28ad01b')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3830.g187243b-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
