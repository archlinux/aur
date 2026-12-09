pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4090.g0c08e7f
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4090.g0c08e7f-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4090.g0c08e7f/opencode-rune-git-0.0.0.dev.r4090.g0c08e7f-1-x86_64.pkg.tar.zst")
sha256sums=('d6a42c4c892fd73d449ac29a707abb271e80773bb8ef4648619e37c93415b828')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4090.g0c08e7f-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
