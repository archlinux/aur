pkgname=opencode-desktop-git-bin
pkgver=0.0.0.dev.r5129.g531bf40
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-0.0.0.dev.r5129.g531bf40-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-0.0.0.dev.r5129.g531bf40/opencode-desktop-git-0.0.0.dev.r5129.g531bf40-1-x86_64.pkg.tar.zst")
sha256sums=('f1052fc232dc36a40a4e6ba2bf22e3c34e91e9ed096a5a2fbeb8c07da25fa7f1')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-0.0.0.dev.r5129.g531bf40-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
