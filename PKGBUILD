pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3914.g252d094
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3914.g252d094-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3914.g252d094/opencode-rune-git-0.0.0.dev.r3914.g252d094-1-x86_64.pkg.tar.zst")
sha256sums=('355cbe1ae1e12bbb04a3c639f9e6b0d8e788f91540132ac6af3ad78b6ca27619')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3914.g252d094-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
