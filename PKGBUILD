pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4295.g6a441f4
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4297.g06d420e-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4295.g6a441f4/opencode-rune-git-0.0.0.dev.r4297.g06d420e-1-x86_64.pkg.tar.zst")
sha256sums=('963b0abd72776fc22c2840d36055869b172a7f6a2156f43287bda4566cbf692b')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4297.g06d420e-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
