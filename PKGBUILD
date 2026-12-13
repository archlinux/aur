pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4879.g16af5ef
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4879.g16af5ef-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4879.g16af5ef/opencode-rune-git-0.0.0.dev.r4879.g16af5ef-1-x86_64.pkg.tar.zst")
sha256sums=('f1bbeb75b1006c7f4ed7db12a7a864c7a46430b09a49e99651e9a716eb7a0573')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4879.g16af5ef-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
