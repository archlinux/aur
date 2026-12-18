pkgname=opencode-desktop-git-bin
pkgver=2.6.3.dev.r5650.g01991d3
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.3.dev.r5650.g01991d3-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.3.dev.r5650.g01991d3/opencode-desktop-git-2.6.3.dev.r5650.g01991d3-1-x86_64.pkg.tar.zst")
sha256sums=('ab28632eb8e9bd77557938393e3f02319c45ed676d3face1a58197c2511c0776')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.3.dev.r5650.g01991d3-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
