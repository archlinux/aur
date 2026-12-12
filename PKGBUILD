pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4865.g4dd80d6
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4867.gaa8a93a-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4865.g4dd80d6/opencode-rune-git-0.0.0.dev.r4867.gaa8a93a-1-x86_64.pkg.tar.zst")
sha256sums=('4cb8e0f9ffc02debb8879de4aacfec32c56eb062c1afeaa1a2a724c7e90f1b06')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4867.gaa8a93a-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
