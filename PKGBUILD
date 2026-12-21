pkgname=opencode-desktop-git-bin
pkgver=2.6.6.dev.r6465.ga9c4e4f
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.6.dev.r6465.ga9c4e4f-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.6.dev.r6465.ga9c4e4f/opencode-desktop-git-2.6.6.dev.r6465.ga9c4e4f-1-x86_64.pkg.tar.zst")
sha256sums=('dedc55a115a67817fd647b194b67bd89b9c06d5011ff9742676cf03d2d729b95')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.6.dev.r6465.ga9c4e4f-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
