pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4755.gdff4124
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4755.gdff4124-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4755.gdff4124/opencode-rune-git-0.0.0.dev.r4755.gdff4124-1-x86_64.pkg.tar.zst")
sha256sums=('e6bbc14b7666d172c2daf44832802f3b369f865d37c38e68f154710ca5e3ed7c')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4755.gdff4124-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
