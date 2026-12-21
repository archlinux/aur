pkgname=opencode-desktop-git-bin
pkgver=2.6.6.dev.r6691.g1bce925
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.6.dev.r6691.g1bce925-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.6.dev.r6691.g1bce925/opencode-desktop-git-2.6.6.dev.r6691.g1bce925-1-x86_64.pkg.tar.zst")
sha256sums=('a24801496cec5177bd55ee6b2fbf2afdc02b07da2b34df5358f70f1127f11e4a')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.6.dev.r6691.g1bce925-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
