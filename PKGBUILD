pkgname=opencode-desktop-git-bin
pkgver=2.5.1.dev.r5271.g8ad8a49
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.5.1.dev.r5274.g8ce4920-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.5.1.dev.r5271.g8ad8a49/opencode-desktop-git-2.5.1.dev.r5274.g8ce4920-1-x86_64.pkg.tar.zst")
sha256sums=('c8f01afbb3d7bbda8ad63b97353c3a14f21282603f3a5890bf3568db6bc89ab4')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.5.1.dev.r5274.g8ce4920-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
