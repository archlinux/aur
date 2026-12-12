pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4724.gb768d23
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4724.gb768d23-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4724.gb768d23/opencode-rune-git-0.0.0.dev.r4724.gb768d23-1-x86_64.pkg.tar.zst")
sha256sums=('b7cee87a8f3d5f836cad658915dfa5f67d6518ac9368708df50e6f02afe08f65')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4724.gb768d23-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
