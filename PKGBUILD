pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4863.gfe70bd9
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4863.gfe70bd9-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4863.gfe70bd9/opencode-rune-git-0.0.0.dev.r4863.gfe70bd9-1-x86_64.pkg.tar.zst")
sha256sums=('3df9185e3c180d93d599c135bb389818e3b7c12a39ef8ba65cbe73d2551b1211')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4863.gfe70bd9-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
