pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3811.g60f99ee
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3812.gba2a6cd-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3811.g60f99ee/opencode-rune-git-0.0.0.dev.r3812.gba2a6cd-1-x86_64.pkg.tar.zst")
sha256sums=('ebc39a26cde8672437d0bc2569826056e878b9c18c1b5e34021473c1151a7c32')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3812.gba2a6cd-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
