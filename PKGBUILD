pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4062.gfa17329
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4063.g8e74176-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4062.gfa17329/opencode-rune-git-0.0.0.dev.r4063.g8e74176-1-x86_64.pkg.tar.zst")
sha256sums=('3dae539998d1e9e516c0aae95793ba28cc1218d26eba3bcc6278e16fa4aa2259')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4063.g8e74176-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
