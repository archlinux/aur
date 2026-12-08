pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3895.gfefe9be
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3895.gfefe9be-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3895.gfefe9be/opencode-rune-git-0.0.0.dev.r3895.gfefe9be-1-x86_64.pkg.tar.zst")
sha256sums=('3fe32f7c086be725be59054d495fd16f51133e101bfdd35025eaa3ce2da78d23')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3895.gfefe9be-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
