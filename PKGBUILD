pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4594.gd41d1e5
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4594.gd41d1e5-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4594.gd41d1e5/opencode-rune-git-0.0.0.dev.r4594.gd41d1e5-1-x86_64.pkg.tar.zst")
sha256sums=('bc338c9685c2add506cfbec84fbb90ea9913a6f3f3e722ac0678cfa9b6bdb950')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4594.gd41d1e5-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
