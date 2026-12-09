pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3935.g4556f91
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3936.g0d610ba-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3935.g4556f91/opencode-rune-git-0.0.0.dev.r3936.g0d610ba-1-x86_64.pkg.tar.zst")
sha256sums=('15c6c1ba5a14f8ff957d2e66f4b2bf3c3200fc464376c3a85419696104413914')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3936.g0d610ba-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
