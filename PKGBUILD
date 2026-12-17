pkgname=opencode-desktop-git-bin
pkgver=2.6.1.dev.r5453.g0a80f72
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.1.dev.r5453.g0a80f72-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.1.dev.r5453.g0a80f72/opencode-desktop-git-2.6.1.dev.r5453.g0a80f72-1-x86_64.pkg.tar.zst")
sha256sums=('a537e89853e70ab5cb7d768f4422a65c31f2b387a2b250b403dda3e66ec24ed2')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.1.dev.r5453.g0a80f72-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
