pkgname=opencode-desktop-git-bin
pkgver=2.6.7.dev.r7126.gdd14a17
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.7.dev.r7126.gdd14a17-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.7.dev.r7126.gdd14a17/opencode-desktop-git-2.6.7.dev.r7126.gdd14a17-1-x86_64.pkg.tar.zst")
sha256sums=('a29d37736a3754a079e8b0546859f6563f9c9058b5bf6bd7712e755254865368')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.7.dev.r7126.gdd14a17-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
