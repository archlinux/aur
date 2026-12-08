pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3866.g31e5e0a
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3866.g31e5e0a-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3866.g31e5e0a/opencode-rune-git-0.0.0.dev.r3866.g31e5e0a-1-x86_64.pkg.tar.zst")
sha256sums=('3e15fc9f2073f48148789bb31d51a5d5c4b1d41ed0d248f735d9d0f46a557b16')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3866.g31e5e0a-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
