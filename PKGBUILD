pkgname=opencode-desktop-git-bin
pkgver=2.5.1.dev.r5171.g79fb30c
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.5.1.dev.r5172.g9882e8f-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.5.1.dev.r5171.g79fb30c/opencode-desktop-git-2.5.1.dev.r5172.g9882e8f-1-x86_64.pkg.tar.zst")
sha256sums=('fead22c5aa1b8541428f29c223b8d58cb409db47d24a0ec72a67f7213f61d307')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.5.1.dev.r5172.g9882e8f-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
