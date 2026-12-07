pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3805.g0672d4e
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3806.g1749014-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3805.g0672d4e/opencode-rune-git-0.0.0.dev.r3806.g1749014-1-x86_64.pkg.tar.zst")
sha256sums=('d34d9257f9c14f5f101447c95364f3b9f540a23d47175def426b9ccc7a58fa8c')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3806.g1749014-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
