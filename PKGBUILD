pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3938.g0e6f88f
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3938.g0e6f88f-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3938.g0e6f88f/opencode-rune-git-0.0.0.dev.r3938.g0e6f88f-1-x86_64.pkg.tar.zst")
sha256sums=('92e54e6ab55cda388deea773739c4096206b7790fa02ec3587abe28e4c646c3b')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3938.g0e6f88f-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
