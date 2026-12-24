pkgname=opencode-desktop-git-bin
pkgver=2.6.7.dev.r7013.g42fd233
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.7.dev.r7013.g42fd233-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.7.dev.r7013.g42fd233/opencode-desktop-git-2.6.7.dev.r7013.g42fd233-1-x86_64.pkg.tar.zst")
sha256sums=('c08a6f49470a689f8eb720532eabe1de745e5b6c89b2b1ccbccd29c735755a45')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.7.dev.r7013.g42fd233-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
