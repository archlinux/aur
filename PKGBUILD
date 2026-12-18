pkgname=opencode-desktop-git-bin
pkgver=2.6.4.dev.r5767.gec85b22
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.4.dev.r5767.gec85b22-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.4.dev.r5767.gec85b22/opencode-desktop-git-2.6.4.dev.r5767.gec85b22-1-x86_64.pkg.tar.zst")
sha256sums=('2e6a47ff41f57d11854c2150253c9e4a3cbed872d99b2d055c492a0f451b1201')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.4.dev.r5767.gec85b22-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
