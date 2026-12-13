pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4901.g2cc6efd
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4901.g2cc6efd-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4901.g2cc6efd/opencode-rune-git-0.0.0.dev.r4901.g2cc6efd-1-x86_64.pkg.tar.zst")
sha256sums=('3e2099e759805a2b1e61df7ac7789279eb361f9f0f58f568098c44fed0a1a709')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4901.g2cc6efd-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
