pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3887.g34c36d1
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3887.g34c36d1-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3887.g34c36d1/opencode-rune-git-0.0.0.dev.r3887.g34c36d1-1-x86_64.pkg.tar.zst")
sha256sums=('3977cd18d0e7b28c288e0bc21688a7de7eee89afe1f1c38c41c85f532bc8425b')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3887.g34c36d1-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
