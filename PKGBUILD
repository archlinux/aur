pkgname=opencode-desktop-git-bin
pkgver=2.7.0.dev.r7185.g1e7bf77
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.7.0.dev.r7185.g1e7bf77-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.7.0.dev.r7185.g1e7bf77/opencode-desktop-git-2.7.0.dev.r7185.g1e7bf77-1-x86_64.pkg.tar.zst")
sha256sums=('5b797bc78a9702fdd8f61a8a9c8ada0ebd398360d5765116754c7a0fa973b7f7')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.7.0.dev.r7185.g1e7bf77-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
