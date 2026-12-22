pkgname=opencode-desktop-git-bin
pkgver=2.6.7.dev.r6925.g3e1fc61
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.7.dev.r6925.g3e1fc61-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.7.dev.r6925.g3e1fc61/opencode-desktop-git-2.6.7.dev.r6925.g3e1fc61-1-x86_64.pkg.tar.zst")
sha256sums=('1ac6d7599726c21671edaf60e8a78b1daadbe41997f58d4590a602608c42485d')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.7.dev.r6925.g3e1fc61-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
