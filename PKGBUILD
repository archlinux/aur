pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4716.g47382c0
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4716.g47382c0-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4716.g47382c0/opencode-rune-git-0.0.0.dev.r4716.g47382c0-1-x86_64.pkg.tar.zst")
sha256sums=('cd00cc1d2d9aa8e243df1b18cc5779c9fa95bd2f35a3cb206ac7aab840a97812')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4716.g47382c0-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
