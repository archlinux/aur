pkgname=opencode-desktop-git-bin
pkgver=2.6.5.dev.r6141.g651640a
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.5.dev.r6141.g651640a-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.5.dev.r6141.g651640a/opencode-desktop-git-2.6.5.dev.r6141.g651640a-1-x86_64.pkg.tar.zst")
sha256sums=('04f17719e2d772e01210a4c4bc4c11cc11e304d70e4eb44da256d0e04588a368')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.5.dev.r6141.g651640a-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
