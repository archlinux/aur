pkgname=opencode-desktop-git-bin
pkgver=2.6.7.dev.r7098.g2057b60
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.7.dev.r7098.g2057b60-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.7.dev.r7098.g2057b60/opencode-desktop-git-2.6.7.dev.r7098.g2057b60-1-x86_64.pkg.tar.zst")
sha256sums=('26daa76e8a9cb4b11ec472e7a3f5cc2a4f52c2569973f2a0279f4882965e8c28')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.7.dev.r7098.g2057b60-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
