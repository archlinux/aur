pkgname=opencode-desktop-git-bin
pkgver=2.7.0.dev.r7191.gbec040a
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.7.0.dev.r7191.gbec040a-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.7.0.dev.r7191.gbec040a/opencode-desktop-git-2.7.0.dev.r7191.gbec040a-1-x86_64.pkg.tar.zst")
sha256sums=('9505ee663cc185f426c83845ccfe4a1c5790d79c623063beb8c90b47be30cd61')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.7.0.dev.r7191.gbec040a-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
