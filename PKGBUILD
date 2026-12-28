pkgname=opencode-desktop-git-bin
pkgver=2.6.7.dev.r7100.g3a1c933
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.7.dev.r7100.g3a1c933-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.7.dev.r7100.g3a1c933/opencode-desktop-git-2.6.7.dev.r7100.g3a1c933-1-x86_64.pkg.tar.zst")
sha256sums=('2a89d8520cbce44b898123afae93ac491b7309a02c2115889047887e1ba0fb0b')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.7.dev.r7100.g3a1c933-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
