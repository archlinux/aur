pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4697.g5352dcb
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4697.g5352dcb-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4697.g5352dcb/opencode-rune-git-0.0.0.dev.r4697.g5352dcb-1-x86_64.pkg.tar.zst")
sha256sums=('17ba71d3eaed2f820dd23f6b858af902e955954c7ced6559501d09d692915e31')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4697.g5352dcb-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
