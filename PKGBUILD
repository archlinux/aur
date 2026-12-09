pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4080.g76c049d
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4082.g3908b50-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4080.g76c049d/opencode-rune-git-0.0.0.dev.r4082.g3908b50-1-x86_64.pkg.tar.zst")
sha256sums=('053d10b96a15cf7cc496d4dabb8a0f6c48337d1729a70ae8c6d83e5a1f9a0e1e')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4082.g3908b50-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
