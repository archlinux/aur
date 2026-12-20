pkgname=opencode-desktop-git-bin
pkgver=2.6.5.dev.r6116.g1eaee95
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.5.dev.r6116.g1eaee95-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.5.dev.r6116.g1eaee95/opencode-desktop-git-2.6.5.dev.r6116.g1eaee95-1-x86_64.pkg.tar.zst")
sha256sums=('c075c1384cde769b01df8580f024f8c0263f3456827d8ce77d0c4a0055ed853d')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.5.dev.r6116.g1eaee95-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
