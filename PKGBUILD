pkgname=opencode-desktop-git-bin
pkgver=2.6.7.dev.r7008.g8d3fd1b
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.7.dev.r7008.g8d3fd1b-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.7.dev.r7008.g8d3fd1b/opencode-desktop-git-2.6.7.dev.r7008.g8d3fd1b-1-x86_64.pkg.tar.zst")
sha256sums=('8a3d2bf8e1d725f45c55d649f03838f66cc33d806f429548e353c853113fbbac')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.7.dev.r7008.g8d3fd1b-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
