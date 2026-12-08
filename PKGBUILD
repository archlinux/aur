pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3861.g93a40d3
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3861.g93a40d3-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3861.g93a40d3/opencode-rune-git-0.0.0.dev.r3861.g93a40d3-1-x86_64.pkg.tar.zst")
sha256sums=('933426d6c33053dbe641a5c5808a6f9f8fc22571dd2b165d941985983481bbdc')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3861.g93a40d3-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
