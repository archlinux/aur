pkgname=opencode-desktop-git-bin
pkgver=2.6.3.dev.r5460.g0b1f2b7
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.3.dev.r5468.ga65f92d-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.3.dev.r5460.g0b1f2b7/opencode-desktop-git-2.6.3.dev.r5468.ga65f92d-1-x86_64.pkg.tar.zst")
sha256sums=('279ec0efaeb5b6a328e02e6825dce78ebb27e1a24bfa7ede578bd2737279b1f5')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.3.dev.r5468.ga65f92d-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
