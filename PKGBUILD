pkgname=opencode-desktop-git-bin
pkgver=2.7.0.dev.r7181.ge9f0c0e
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.7.0.dev.r7181.ge9f0c0e-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.7.0.dev.r7181.ge9f0c0e/opencode-desktop-git-2.7.0.dev.r7181.ge9f0c0e-1-x86_64.pkg.tar.zst")
sha256sums=('bfc631d1a5f395bfeb25f72bdf6726807007ae8d52f4aa686f4ab882aacc7516')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.7.0.dev.r7181.ge9f0c0e-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
