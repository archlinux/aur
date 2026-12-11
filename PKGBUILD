pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4699.gfed807e
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4700.ge364c56-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4699.gfed807e/opencode-rune-git-0.0.0.dev.r4700.ge364c56-1-x86_64.pkg.tar.zst")
sha256sums=('2233801ec5f4a822c7e79bd63541b66cdf65de43b3b4f8c330f5820c7ba68ad4')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4700.ge364c56-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
