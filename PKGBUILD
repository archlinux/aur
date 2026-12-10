pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4439.gf2b62f2
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4441.g89307d8-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4439.gf2b62f2/opencode-rune-git-0.0.0.dev.r4441.g89307d8-1-x86_64.pkg.tar.zst")
sha256sums=('f6cf28077dd24806861bb8f3bf5708ef916103d30314fa098cd5b58a61a544bb')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4441.g89307d8-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
