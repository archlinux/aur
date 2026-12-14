pkgname=opencode-desktop-git-bin
pkgver=0.0.0.dev.r5052.gf4f490d
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-0.0.0.dev.r5052.gf4f490d-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-0.0.0.dev.r5052.gf4f490d/opencode-desktop-git-0.0.0.dev.r5052.gf4f490d-1-x86_64.pkg.tar.zst")
sha256sums=('865fa6d6ec1fd04eaf9a7390a7ba74e6ae9dc408610f131958f41ee9247201d5')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-0.0.0.dev.r5052.gf4f490d-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
