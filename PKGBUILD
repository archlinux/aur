pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3900.g047a8f8
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3901.ge1e5239-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3900.g047a8f8/opencode-rune-git-0.0.0.dev.r3901.ge1e5239-1-x86_64.pkg.tar.zst")
sha256sums=('72ef36bd0bab7dfc894322ae52f4dce51b1b586a37b532233ae182a7ce21136a')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3901.ge1e5239-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
