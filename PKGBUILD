pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4765.g3db4091
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4765.g3db4091-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4765.g3db4091/opencode-rune-git-0.0.0.dev.r4765.g3db4091-1-x86_64.pkg.tar.zst")
sha256sums=('aa03db145ac35bf3c4a5d82e2de56d5a9cd8d28d62cc4e0f339f96ac107edbd8')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4765.g3db4091-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
