pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3800.g90a9027
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3800.g90a9027-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3800.g90a9027/opencode-rune-git-0.0.0.dev.r3800.g90a9027-1-x86_64.pkg.tar.zst")
sha256sums=('50e24e54232f6a0dacb0e76aa8d604574ce0d4f7d9e2a9e24ce7df74d225cdc7')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3800.g90a9027-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
