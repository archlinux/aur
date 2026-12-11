pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4568.geee14db
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4568.geee14db-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4568.geee14db/opencode-rune-git-0.0.0.dev.r4568.geee14db-1-x86_64.pkg.tar.zst")
sha256sums=('6d24ef3e3a8a466703a5e30da27dcb371489bb8e97781f2a3e183e1253d3a189')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4568.geee14db-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
