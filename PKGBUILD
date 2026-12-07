pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3843.g0b40a22
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3843.g0b40a22-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3843.g0b40a22/opencode-rune-git-0.0.0.dev.r3843.g0b40a22-1-x86_64.pkg.tar.zst")
sha256sums=('4fa601ab21797cd97ed1f4d06b8d6c612704f5632144796c1a2b0f0af689ac62')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3843.g0b40a22-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
