pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4958.g6396465
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4958.g6396465-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4958.g6396465/opencode-rune-git-0.0.0.dev.r4958.g6396465-1-x86_64.pkg.tar.zst")
sha256sums=('33dc993f061c3d26e56293373c28d8a12ce9e54a05981d8238c74e2785db914c')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4958.g6396465-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
