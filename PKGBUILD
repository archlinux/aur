pkgname=opencode-desktop-git-bin
pkgver=2.5.1.dev.r5192.ge91ebfa
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.5.1.dev.r5192.ge91ebfa-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.5.1.dev.r5192.ge91ebfa/opencode-desktop-git-2.5.1.dev.r5192.ge91ebfa-1-x86_64.pkg.tar.zst")
sha256sums=('6b8d60e931cb3979907c00e9a1bd22a8c203a631525358f9680bab03154d825b')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.5.1.dev.r5192.ge91ebfa-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
