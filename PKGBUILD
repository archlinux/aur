pkgname=opencode-desktop-git-bin
pkgver=2.5.1.dev.r5260.ge789076
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.5.1.dev.r5261.gf3353cf-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.5.1.dev.r5260.ge789076/opencode-desktop-git-2.5.1.dev.r5261.gf3353cf-1-x86_64.pkg.tar.zst")
sha256sums=('c188b23981291a2e3ae236c761ecade994298f7d1ccf86f93d90dbca375df2ce')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.5.1.dev.r5261.gf3353cf-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
