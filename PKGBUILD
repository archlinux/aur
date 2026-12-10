pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4162.ga44c927
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4162.ga44c927-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4162.ga44c927/opencode-rune-git-0.0.0.dev.r4162.ga44c927-1-x86_64.pkg.tar.zst")
sha256sums=('5167bd49014ce8aafe5677b013559cd30f715c1c75454c4581ba0eef2f987987')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4162.ga44c927-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
