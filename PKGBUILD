pkgname=opencode-desktop-git-bin
pkgver=2.6.7.dev.r7105.g2e1502c
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.7.dev.r7105.g2e1502c-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.7.dev.r7105.g2e1502c/opencode-desktop-git-2.6.7.dev.r7105.g2e1502c-1-x86_64.pkg.tar.zst")
sha256sums=('83e95de1ebf1a85ba53ad7a628e8ffd9d9cccbcb29b5e15b6526f937ba94bc6b')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.7.dev.r7105.g2e1502c-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
