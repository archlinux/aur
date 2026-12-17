pkgname=opencode-desktop-git-bin
pkgver=2.5.1.dev.r5369.gf56d568
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.5.1.dev.r5372.g59ce64e-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.5.1.dev.r5369.gf56d568/opencode-desktop-git-2.5.1.dev.r5372.g59ce64e-1-x86_64.pkg.tar.zst")
sha256sums=('65c416cc18f791db424f1bb9f11c5ebf1335dead5beff36044e22547888fea78')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.5.1.dev.r5372.g59ce64e-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
