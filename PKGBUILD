pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4666.g06ad099
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4666.g06ad099-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4666.g06ad099/opencode-rune-git-0.0.0.dev.r4666.g06ad099-1-x86_64.pkg.tar.zst")
sha256sums=('fd2ca1047ac6eb6bf0557b9234e6b603b81118f8bf0e577009129f8493f8b7f4')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4666.g06ad099-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
