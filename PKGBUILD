pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3872.g5f15a9c
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3872.g5f15a9c-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3872.g5f15a9c/opencode-rune-git-0.0.0.dev.r3872.g5f15a9c-1-x86_64.pkg.tar.zst")
sha256sums=('1bfec4d8cdf410a5ee7d13d56cdea7885348bcf5a25a557b1155059d6ba9e402')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3872.g5f15a9c-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
