pkgname=opencode-desktop-git-bin
pkgver=2.6.4.dev.r5714.g0436d6e
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.4.dev.r5714.g0436d6e-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.4.dev.r5714.g0436d6e/opencode-desktop-git-2.6.4.dev.r5714.g0436d6e-1-x86_64.pkg.tar.zst")
sha256sums=('bb1a8f47a8f12e6568c50f90dff499dcb6ad9aab8dec58f5b2bf1fef347a85a7')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.4.dev.r5714.g0436d6e-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
