pkgname=opencode-desktop-git-bin
pkgver=2.6.7.dev.r7104.g7fafc0b
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.7.dev.r7104.g7fafc0b-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.7.dev.r7104.g7fafc0b/opencode-desktop-git-2.6.7.dev.r7104.g7fafc0b-1-x86_64.pkg.tar.zst")
sha256sums=('c1f5f67eeceb1defda70315375d18aaec62271275c17f05e8237051af763d6d7')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.7.dev.r7104.g7fafc0b-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
