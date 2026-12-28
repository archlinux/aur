pkgname=opencode-desktop-git-bin
pkgver=2.6.7.dev.r7102.g4b0d5eb
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.7.dev.r7102.g4b0d5eb-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.7.dev.r7102.g4b0d5eb/opencode-desktop-git-2.6.7.dev.r7102.g4b0d5eb-1-x86_64.pkg.tar.zst")
sha256sums=('8dd91095e33e9a0b43e1a9002756700cc0d642fc788b0177befbf7c4c244a342')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.7.dev.r7102.g4b0d5eb-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
