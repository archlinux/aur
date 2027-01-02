pkgname=opencode-desktop-git-bin
pkgver=2.7.0.dev.r7228.g97f0a75
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.7.0.dev.r7228.g97f0a75-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.7.0.dev.r7228.g97f0a75/opencode-desktop-git-2.7.0.dev.r7228.g97f0a75-1-x86_64.pkg.tar.zst")
sha256sums=('a4df59ed7763dc8410eb54d0d81541d7302332032f71da1bd86b2a27517ffb1e')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.7.0.dev.r7228.g97f0a75-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
