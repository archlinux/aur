pkgname=opencode-desktop-git-bin
pkgver=2.5.1.dev.r5164.g6a9c190
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.0.0.dev.r5165.g7e4df8c-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.5.1.dev.r5164.g6a9c190/opencode-desktop-git-2.0.0.dev.r5165.g7e4df8c-1-x86_64.pkg.tar.zst")
sha256sums=('a3876a417f565a06b098e02750cd7f487c114804e28d3a3eb1011bec621c4159')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.0.0.dev.r5165.g7e4df8c-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
