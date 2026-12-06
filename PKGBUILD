pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3785.g04a5e61
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3785.g04a5e61-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3785.g04a5e61/opencode-rune-git-0.0.0.dev.r3785.g04a5e61-1-x86_64.pkg.tar.zst")
sha256sums=('7ae1cee2bb143fe2c3dc7c05b100322cc7384989d5b1845a1f562cc99eec970b')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3785.g04a5e61-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
