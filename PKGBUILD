pkgname=opencode-desktop-git-bin
pkgver=2.6.6.dev.r6245.gd310de2
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.6.dev.r6245.gd310de2-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.6.dev.r6245.gd310de2/opencode-desktop-git-2.6.6.dev.r6245.gd310de2-1-x86_64.pkg.tar.zst")
sha256sums=('b1d960e2ff67bf0521f82870f3592342559ab73346175c484caa0026a8109b6a')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.6.dev.r6245.gd310de2-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
