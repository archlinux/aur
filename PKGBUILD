pkgname=opencode-desktop-git-bin
pkgver=2.6.7.dev.r7110.gc0260f1
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.7.dev.r7110.gc0260f1-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.7.dev.r7110.gc0260f1/opencode-desktop-git-2.6.7.dev.r7110.gc0260f1-1-x86_64.pkg.tar.zst")
sha256sums=('83af08203c48c86ec1c14f76104c56c843616ac1753776f237649dd30d49471c')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.7.dev.r7110.gc0260f1-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
