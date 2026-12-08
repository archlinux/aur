pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3863.geb44f81
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3863.geb44f81-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3863.geb44f81/opencode-rune-git-0.0.0.dev.r3863.geb44f81-1-x86_64.pkg.tar.zst")
sha256sums=('7b9cb7208fa33b6d6d507c4b97de89234cfc9d21c2d91ea1f7cb5bf3e7c042d2')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3863.geb44f81-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
