pkgname=opencode-desktop-git-bin
pkgver=2.6.7.dev.r7078.g290bf84
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.7.dev.r7078.g290bf84-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.7.dev.r7078.g290bf84/opencode-desktop-git-2.6.7.dev.r7078.g290bf84-1-x86_64.pkg.tar.zst")
sha256sums=('8e75f558a9f41b5aef1bef01b3952aeefb340c78cbc8f0d9f6796c92c1e27ed4')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.7.dev.r7078.g290bf84-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
