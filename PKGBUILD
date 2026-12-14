pkgname=opencode-desktop-git-bin
pkgver=0.0.0.dev.r5025.g7ca4d66
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-0.0.0.dev.r5026.g1c4e4f8-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-0.0.0.dev.r5025.g7ca4d66/opencode-desktop-git-0.0.0.dev.r5026.g1c4e4f8-1-x86_64.pkg.tar.zst")
sha256sums=('e39a36cf2561142fa3384c05c54aa79b5e8c04a2f16ebc9886dfa558f1a0b2c4')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-0.0.0.dev.r5026.g1c4e4f8-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
