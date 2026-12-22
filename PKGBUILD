pkgname=opencode-desktop-git-bin
pkgver=2.6.6.dev.r6800.g0e46b9d
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.6.dev.r6800.g0e46b9d-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.6.dev.r6800.g0e46b9d/opencode-desktop-git-2.6.6.dev.r6800.g0e46b9d-1-x86_64.pkg.tar.zst")
sha256sums=('967e780ceaacaf1b68ada501b4ecea6b61c5fd64ea3713bb64c7281d639e95a6')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.6.dev.r6800.g0e46b9d-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
