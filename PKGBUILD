pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4305.g1567d30
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4307.g8cf24d4-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4305.g1567d30/opencode-rune-git-0.0.0.dev.r4307.g8cf24d4-1-x86_64.pkg.tar.zst")
sha256sums=('a396530a598aa62a7243519ea64ee3c89c07e3b6a5e3330e9230e0cc223a786f')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4307.g8cf24d4-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
