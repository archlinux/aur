pkgname=opencode-desktop-git-bin
pkgver=2.6.4.dev.r6102.g509e814
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.4.dev.r6102.g509e814-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.4.dev.r6102.g509e814/opencode-desktop-git-2.6.4.dev.r6102.g509e814-1-x86_64.pkg.tar.zst")
sha256sums=('032649561c7fbb8634887b43e3eb6b233b37b0a0c965a8bc63a3164c24153a7e')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.4.dev.r6102.g509e814-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
