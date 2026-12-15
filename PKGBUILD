pkgname=opencode-desktop-git-bin
pkgver=0.0.0.dev.r5145.g0c8af8e
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-0.0.0.dev.r5145.g0c8af8e-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-0.0.0.dev.r5145.g0c8af8e/opencode-desktop-git-0.0.0.dev.r5145.g0c8af8e-1-x86_64.pkg.tar.zst")
sha256sums=('492c859f1b24b6d2b8f1a4772be80051d9ccda23c570daa7338db4b180c063f3')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-0.0.0.dev.r5145.g0c8af8e-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
