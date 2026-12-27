pkgname=opencode-desktop-git-bin
pkgver=2.6.7.dev.r7081.g9161ad3
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.7.dev.r7081.g9161ad3-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.7.dev.r7081.g9161ad3/opencode-desktop-git-2.6.7.dev.r7081.g9161ad3-1-x86_64.pkg.tar.zst")
sha256sums=('29d8b6b3af5c8c5754fae704a1cae329a278af86bd0423eb22a47c81179f6bbd')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.7.dev.r7081.g9161ad3-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
