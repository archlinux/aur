pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3817.g251815b
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3817.g251815b-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3817.g251815b/opencode-rune-git-0.0.0.dev.r3817.g251815b-1-x86_64.pkg.tar.zst")
sha256sums=('5031b402125711da56ed87e761e8077ab34b9d03d6dc20ae41e05a08babdc649')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3817.g251815b-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
