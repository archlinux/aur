pkgname=opencode-desktop-git-bin
pkgver=2.6.6.dev.r6193.ge974169
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.6.dev.r6193.ge974169-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.6.dev.r6193.ge974169/opencode-desktop-git-2.6.6.dev.r6193.ge974169-1-x86_64.pkg.tar.zst")
sha256sums=('c995f8bd5effc7490f780121790c868dd904bb174af842cbf0974fa70a996c3f')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.6.dev.r6193.ge974169-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
