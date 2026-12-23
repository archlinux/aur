pkgname=opencode-desktop-git-bin
pkgver=2.6.7.dev.r6997.g1aa2f66
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.7.dev.r6997.g1aa2f66-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.7.dev.r6997.g1aa2f66/opencode-desktop-git-2.6.7.dev.r6997.g1aa2f66-1-x86_64.pkg.tar.zst")
sha256sums=('d06d2868a533397d9991a95c2238ba12eb3dec59ea30ff8bd7f7ee5bd18a703c')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.7.dev.r6997.g1aa2f66-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
