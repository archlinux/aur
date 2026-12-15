pkgname=opencode-desktop-git-bin
pkgver=0.0.0.dev.r5109.g81ca0db
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-0.0.0.dev.r5110.gc7a2088-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-0.0.0.dev.r5109.g81ca0db/opencode-desktop-git-0.0.0.dev.r5110.gc7a2088-1-x86_64.pkg.tar.zst")
sha256sums=('e833492a2cfb4691010d7b323756a94a7a732e0c67e39004afe1043ffd968032')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-0.0.0.dev.r5110.gc7a2088-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
