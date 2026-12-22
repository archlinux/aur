pkgname=opencode-desktop-git-bin
pkgver=2.6.7.dev.r6995.gaa72007
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.7.dev.r6995.gaa72007-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.7.dev.r6995.gaa72007/opencode-desktop-git-2.6.7.dev.r6995.gaa72007-1-x86_64.pkg.tar.zst")
sha256sums=('88b51637c17e811d8a339367e6871e1079d9ba517805306662abd92b2c87b5b6')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.7.dev.r6995.gaa72007-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
