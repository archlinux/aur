pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3859.g3d8945e
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3859.g3d8945e-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3859.g3d8945e/opencode-rune-git-0.0.0.dev.r3859.g3d8945e-1-x86_64.pkg.tar.zst")
sha256sums=('c7864c2ae04876d83a3c15302d92eec08a4341c8d9774d7f457ea2eaf85ee9dc')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3859.g3d8945e-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
