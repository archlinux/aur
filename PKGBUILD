pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3946.g59113c2
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3947.g55bdc00-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3946.g59113c2/opencode-rune-git-0.0.0.dev.r3947.g55bdc00-1-x86_64.pkg.tar.zst")
sha256sums=('cf6fdb9ac02d57325810868a2559ba75ab55cb6fe6daf1fddcaf25f9e3d54b2a')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3947.g55bdc00-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
