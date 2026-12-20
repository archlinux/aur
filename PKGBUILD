pkgname=opencode-desktop-git-bin
pkgver=2.6.6.dev.r6276.g0c80eff
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.6.dev.r6276.g0c80eff-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.6.dev.r6276.g0c80eff/opencode-desktop-git-2.6.6.dev.r6276.g0c80eff-1-x86_64.pkg.tar.zst")
sha256sums=('d7ac1027b11fd2e45575904404980c5d45ca877a28058a588f9c39b9b5a04045')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.6.dev.r6276.g0c80eff-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
