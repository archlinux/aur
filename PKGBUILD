pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4631.g02b99e1
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4633.gabc893a-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4631.g02b99e1/opencode-rune-git-0.0.0.dev.r4633.gabc893a-1-x86_64.pkg.tar.zst")
sha256sums=('0e36b302b5a1af71c79e46c9568fd501f7d64abd5bb5c1e9ecca18d6b14be99a')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4633.gabc893a-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
