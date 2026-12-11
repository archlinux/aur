pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4682.g209ded8
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4682.g209ded8-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4682.g209ded8/opencode-rune-git-0.0.0.dev.r4682.g209ded8-1-x86_64.pkg.tar.zst")
sha256sums=('61a1d3b175f6f584985af91462e47148510aac19ce78ed4a213af46fdf5e8de9')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4682.g209ded8-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
