pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3777.gc4dac6b
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3777.gc4dac6b-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3777.gc4dac6b/opencode-rune-git-0.0.0.dev.r3777.gc4dac6b-1-x86_64.pkg.tar.zst")
sha256sums=('cc12fbd3e189d37f55aee425ee356731da93781107f1f62203ce3bc780504702')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3777.gc4dac6b-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
