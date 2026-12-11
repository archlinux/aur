pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4690.g83ba44f
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4690.g83ba44f-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4690.g83ba44f/opencode-rune-git-0.0.0.dev.r4690.g83ba44f-1-x86_64.pkg.tar.zst")
sha256sums=('16088d5b82be95135c7bfaf900e20e61d98c3a020e54c7432545eb5d4bb25064')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4690.g83ba44f-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
