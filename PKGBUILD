pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4855.g9650861
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4855.g9650861-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4855.g9650861/opencode-rune-git-0.0.0.dev.r4855.g9650861-1-x86_64.pkg.tar.zst")
sha256sums=('3ab00589851bac2f001ad214b7a2ef62f5bd38a8d756aa0ac673270ca247e42c')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4855.g9650861-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
