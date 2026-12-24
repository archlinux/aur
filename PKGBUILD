pkgname=opencode-desktop-git-bin
pkgver=2.6.7.dev.r7009.g4e02b57
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.7.dev.r7009.g4e02b57-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.7.dev.r7009.g4e02b57/opencode-desktop-git-2.6.7.dev.r7009.g4e02b57-1-x86_64.pkg.tar.zst")
sha256sums=('212e82c3fda9670603bb6f20b909b8d461db1549e2867ce1d009ff368ad751dc')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.7.dev.r7009.g4e02b57-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
