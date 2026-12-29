pkgname=opencode-desktop-git-bin
pkgver=2.6.7.dev.r7117.ge904f08
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.7.dev.r7117.ge904f08-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.7.dev.r7117.ge904f08/opencode-desktop-git-2.6.7.dev.r7117.ge904f08-1-x86_64.pkg.tar.zst")
sha256sums=('b8eec4e1de521aa4aca6d076cceaf7b8bd63bdf3ad41485117f59d815c690a2f')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.7.dev.r7117.ge904f08-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
