pkgname=opencode-desktop-git-bin
pkgver=2.6.7.dev.r7023.g0f4a1b3
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.7.dev.r7023.g0f4a1b3-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.7.dev.r7023.g0f4a1b3/opencode-desktop-git-2.6.7.dev.r7023.g0f4a1b3-1-x86_64.pkg.tar.zst")
sha256sums=('5aac901b666246d60875adf3b5c46331e1ab597cc5d72fe35a527179746630bb')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.7.dev.r7023.g0f4a1b3-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
