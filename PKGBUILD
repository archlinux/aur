pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4773.g74f3bf4
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4773.g74f3bf4-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4773.g74f3bf4/opencode-rune-git-0.0.0.dev.r4773.g74f3bf4-1-x86_64.pkg.tar.zst")
sha256sums=('421cb64c4cb9dde36a1f751bf541f3378a493fce500b3e4fc8eb1444d2fa93f6')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4773.g74f3bf4-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
