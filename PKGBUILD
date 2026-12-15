pkgname=opencode-desktop-git-bin
pkgver=0.0.0.dev.r5101.g2e6e2f3
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-0.0.0.dev.r5103.gd967df8-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-0.0.0.dev.r5101.g2e6e2f3/opencode-desktop-git-0.0.0.dev.r5103.gd967df8-1-x86_64.pkg.tar.zst")
sha256sums=('a66a3cb637989ad71f41ec82d6bbbcd4e63328c8e9b22650aed6c49b1c14a254')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-0.0.0.dev.r5103.gd967df8-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
