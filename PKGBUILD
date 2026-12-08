pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3913.g54530c7
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3913.g54530c7-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3913.g54530c7/opencode-rune-git-0.0.0.dev.r3913.g54530c7-1-x86_64.pkg.tar.zst")
sha256sums=('eb8a2443a8374d396bd9f84c73c9dae62e799170db38afc972cf0c204ceacbe8')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3913.g54530c7-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
