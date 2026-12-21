pkgname=opencode-desktop-git-bin
pkgver=2.6.6.dev.r6459.g03a30c3
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.6.dev.r6459.g03a30c3-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.6.dev.r6459.g03a30c3/opencode-desktop-git-2.6.6.dev.r6459.g03a30c3-1-x86_64.pkg.tar.zst")
sha256sums=('28aa39e1d5e6f52dfc84a8e5d254c8a6fb5e85a9294d927abf9e702d90e92798')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.6.dev.r6459.g03a30c3-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
