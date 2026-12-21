pkgname=opencode-desktop-git-bin
pkgver=2.6.6.dev.r6556.g4670e14
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.6.dev.r6556.g4670e14-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.6.dev.r6556.g4670e14/opencode-desktop-git-2.6.6.dev.r6556.g4670e14-1-x86_64.pkg.tar.zst")
sha256sums=('a4ed1d58438597c16e43f82e8adcfafaf97fc38afa5358ecb2018143b4f63d11')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.6.dev.r6556.g4670e14-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
