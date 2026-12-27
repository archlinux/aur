pkgname=opencode-desktop-git-bin
pkgver=2.6.7.dev.r7084.g67c9ff8
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.7.dev.r7084.g67c9ff8-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.7.dev.r7084.g67c9ff8/opencode-desktop-git-2.6.7.dev.r7084.g67c9ff8-1-x86_64.pkg.tar.zst")
sha256sums=('debb647b7534a38aa46f766c724327798bc24e8fea3b3df8d8f85bf7a6da190e')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.7.dev.r7084.g67c9ff8-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
