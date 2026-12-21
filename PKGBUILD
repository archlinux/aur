pkgname=opencode-desktop-git-bin
pkgver=2.6.6.dev.r6464.g46805af
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.6.dev.r6464.g46805af-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.6.dev.r6464.g46805af/opencode-desktop-git-2.6.6.dev.r6464.g46805af-1-x86_64.pkg.tar.zst")
sha256sums=('51ccf6bc084fbe28ac72ebdb6ef986bf210afd4c8739c868caefb6d52dfc6aab')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.6.dev.r6464.g46805af-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
