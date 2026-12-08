pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3908.g34a709b
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3910.gc6c46fb-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3908.g34a709b/opencode-rune-git-0.0.0.dev.r3910.gc6c46fb-1-x86_64.pkg.tar.zst")
sha256sums=('fed7dd8d492665f37bdb2afe33aa7e0655345827a3ddb7a8c7fe8603816176d2')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3910.gc6c46fb-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
