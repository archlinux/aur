pkgname=opencode-desktop-git-bin
pkgver=0.0.0.dev.r4990.ga03f753
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-0.0.0.dev.r4990.ga03f753-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-0.0.0.dev.r4990.ga03f753/opencode-desktop-git-0.0.0.dev.r4990.ga03f753-1-x86_64.pkg.tar.zst")
sha256sums=('3f0d878303fb46ed37d13347d8086c08c712b7a78289e252a11f52396744e69c')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-0.0.0.dev.r4990.ga03f753-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
