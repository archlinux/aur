pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4917.ga2b7dd3
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4918.g67ba7e3-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4917.ga2b7dd3/opencode-rune-git-0.0.0.dev.r4918.g67ba7e3-1-x86_64.pkg.tar.zst")
sha256sums=('67566dba4b41bd03290e2b293f9ab080ac3485068512850b901f3a601f03987b')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4918.g67ba7e3-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
