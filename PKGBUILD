pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4567.g3919a05
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4567.g3919a05-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4567.g3919a05/opencode-rune-git-0.0.0.dev.r4567.g3919a05-1-x86_64.pkg.tar.zst")
sha256sums=('0f13f10a391c6475801d6e6fef174b91115346969f02f2b993200c523bd5d370')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4567.g3919a05-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
