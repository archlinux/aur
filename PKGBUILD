pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4149.g6c0b50b
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4149.g6c0b50b-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4149.g6c0b50b/opencode-rune-git-0.0.0.dev.r4149.g6c0b50b-1-x86_64.pkg.tar.zst")
sha256sums=('2de62aa54f20bf4abe3bfbb47e11668d428b0841d5c527ef63a4b95cf160364d')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4149.g6c0b50b-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
