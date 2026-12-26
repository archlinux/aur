pkgname=opencode-desktop-git-bin
pkgver=2.6.7.dev.r7024.g781a52d
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.7.dev.r7024.g781a52d-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.7.dev.r7024.g781a52d/opencode-desktop-git-2.6.7.dev.r7024.g781a52d-1-x86_64.pkg.tar.zst")
sha256sums=('a4382cd7ca29556a683ec530d8d18495ed05dff34737dfce5f6952a648416097')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.7.dev.r7024.g781a52d-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
