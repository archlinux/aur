pkgname=opencode-desktop-git-bin
pkgver=2.6.5.dev.r6127.g8134673
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.5.dev.r6127.g8134673-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.5.dev.r6127.g8134673/opencode-desktop-git-2.6.5.dev.r6127.g8134673-1-x86_64.pkg.tar.zst")
sha256sums=('04d7a7169851d7384ed545420fd72bac201085f3efbe97bb558fd0278e3b4a11')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.5.dev.r6127.g8134673-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
