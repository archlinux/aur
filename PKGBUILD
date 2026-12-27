pkgname=opencode-desktop-git-bin
pkgver=2.6.7.dev.r7079.g508d36b
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.7.dev.r7079.g508d36b-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.7.dev.r7079.g508d36b/opencode-desktop-git-2.6.7.dev.r7079.g508d36b-1-x86_64.pkg.tar.zst")
sha256sums=('eb5cbc85b73e291e11caacdb01d368f10f5ae92574fe493f8b629febae49da42')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.7.dev.r7079.g508d36b-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
