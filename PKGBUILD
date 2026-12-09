pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3963.g2c32ba5
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3964.g27e370c-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3963.g2c32ba5/opencode-rune-git-0.0.0.dev.r3964.g27e370c-1-x86_64.pkg.tar.zst")
sha256sums=('04658c3e323beee1abe6990cca8221af1fdef45c648206f608fd9b2467f54bbd')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3964.g27e370c-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
