pkgname=opencode-desktop-git-bin
pkgver=2.6.6.dev.r6561.g8bfd863
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.6.dev.r6561.g8bfd863-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.6.dev.r6561.g8bfd863/opencode-desktop-git-2.6.6.dev.r6561.g8bfd863-1-x86_64.pkg.tar.zst")
sha256sums=('a2104d45890f1c35794d2d0bfdaf93ac20128f1315d07e3f5d56aad2038caa57')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.6.dev.r6561.g8bfd863-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
