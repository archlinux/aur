pkgname=opencode-desktop-git-bin
pkgver=2.6.6.dev.r6698.g7405127
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.6.dev.r6698.g7405127-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.6.dev.r6698.g7405127/opencode-desktop-git-2.6.6.dev.r6698.g7405127-1-x86_64.pkg.tar.zst")
sha256sums=('f35bf646d80f0529d5cd40e2148310afc0014c59caa30ba5a16e9e887d9eff02')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.6.dev.r6698.g7405127-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
