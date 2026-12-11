pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4622.g602146d
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4626.g87a893e-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4622.g602146d/opencode-rune-git-0.0.0.dev.r4626.g87a893e-1-x86_64.pkg.tar.zst")
sha256sums=('f22bc3d382337dcccfc9e551cf3a4ba28c5cd23839547f3893a6678498c95b87')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4626.g87a893e-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
