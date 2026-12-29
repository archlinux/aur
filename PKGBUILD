pkgname=opencode-desktop-git-bin
pkgver=2.7.0.dev.r7136.g5942f43
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.7.0.dev.r7136.g5942f43-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.7.0.dev.r7136.g5942f43/opencode-desktop-git-2.7.0.dev.r7136.g5942f43-1-x86_64.pkg.tar.zst")
sha256sums=('d8b1d5975ea53fdb9a61acebe3db28aa33c3b9baf9cc1dba03f6c2f7235e2399')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.7.0.dev.r7136.g5942f43-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
