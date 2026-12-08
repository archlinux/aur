pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3874.g2b0c923
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3874.g2b0c923-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3874.g2b0c923/opencode-rune-git-0.0.0.dev.r3874.g2b0c923-1-x86_64.pkg.tar.zst")
sha256sums=('928ea9be9421692bd6132eeebfc3c2370bc306098588c36ee507ab1e06363581')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3874.g2b0c923-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
