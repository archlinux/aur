pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4564.g2bd71f9
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4564.g2bd71f9-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4564.g2bd71f9/opencode-rune-git-0.0.0.dev.r4564.g2bd71f9-1-x86_64.pkg.tar.zst")
sha256sums=('54e4bb1eafb3e147f96529359dd35ec3bb9571b9f4a64b531ee8ac73117875fa')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4564.g2bd71f9-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
