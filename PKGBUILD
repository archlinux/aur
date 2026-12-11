pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4706.g75eaa7b
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4708.g1180081-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4706.g75eaa7b/opencode-rune-git-0.0.0.dev.r4708.g1180081-1-x86_64.pkg.tar.zst")
sha256sums=('0ab5eb918e19c5c9fa4e5478ca462d47d14415358bd75517aa69a567644b26bc')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4708.g1180081-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
