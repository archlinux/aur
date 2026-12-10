pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4188.g275b019
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4188.g275b019-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4188.g275b019/opencode-rune-git-0.0.0.dev.r4188.g275b019-1-x86_64.pkg.tar.zst")
sha256sums=('4f535032a051325ac8b0c1f18d728d7cadae085d6c3b550e946927a22edf760d')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4188.g275b019-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
