pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4743.g4307d30
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4743.g4307d30-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4743.g4307d30/opencode-rune-git-0.0.0.dev.r4743.g4307d30-1-x86_64.pkg.tar.zst")
sha256sums=('b58ffea4f8f426e1793e611ea9bc9d4a9e0bf610ebe7812cfeda68302522128d')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4743.g4307d30-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
