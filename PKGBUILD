pkgname=opencode-desktop-git-bin
pkgver=2.6.6.dev.r6779.gfa8a4bf
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.6.dev.r6779.gfa8a4bf-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.6.dev.r6779.gfa8a4bf/opencode-desktop-git-2.6.6.dev.r6779.gfa8a4bf-1-x86_64.pkg.tar.zst")
sha256sums=('0e92673f70cc5ae615d4b0da3c50241fd7f2cc7358bf1e18c367936459ff7238')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.6.dev.r6779.gfa8a4bf-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
