pkgname=opencode-desktop-git-bin
pkgver=2.6.6.dev.r6443.g2090437
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.6.dev.r6443.g2090437-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.6.dev.r6443.g2090437/opencode-desktop-git-2.6.6.dev.r6443.g2090437-1-x86_64.pkg.tar.zst")
sha256sums=('33fc976f3ee42d0d7f0b2652119984e13ff24426eba78a0190ff33570f922549')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.6.dev.r6443.g2090437-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
