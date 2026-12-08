pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3870.g621daa6
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3870.g621daa6-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3870.g621daa6/opencode-rune-git-0.0.0.dev.r3870.g621daa6-1-x86_64.pkg.tar.zst")
sha256sums=('adc24df2a3a0de091a216f041ee91023190d2ecd55a3236ee40efb943fc01065')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3870.g621daa6-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
