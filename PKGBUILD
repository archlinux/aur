pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3923.g075ccb7
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3923.g075ccb7-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3923.g075ccb7/opencode-rune-git-0.0.0.dev.r3923.g075ccb7-1-x86_64.pkg.tar.zst")
sha256sums=('ca224d88d255ffaa9c05454d8185e2c447d44b84e862c15c1b15df240361b400')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3923.g075ccb7-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
