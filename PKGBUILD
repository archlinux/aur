pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4910.g27e999c
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4910.g27e999c-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4910.g27e999c/opencode-rune-git-0.0.0.dev.r4910.g27e999c-1-x86_64.pkg.tar.zst")
sha256sums=('eef0410cf9e9dcac57ccea63fa03150cbbbdbfb83674bd875127910abef15ddc')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4910.g27e999c-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
