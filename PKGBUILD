pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4087.gd396cc8
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4089.g5ca08a2-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4087.gd396cc8/opencode-rune-git-0.0.0.dev.r4089.g5ca08a2-1-x86_64.pkg.tar.zst")
sha256sums=('29e10c3a1f8ee1fc45dd710af24cd37460f92a03b872d8556b4afeec19f69939')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4089.g5ca08a2-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
