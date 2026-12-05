pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3728.g0b97a1d
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3728.g0b97a1d-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3728.g0b97a1d/opencode-rune-git-0.0.0.dev.r3728.g0b97a1d-1-x86_64.pkg.tar.zst")
sha256sums=('48ef269f779b88672bbd2988248756df52c6aae72bec207d655164920d89dfa7')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3728.g0b97a1d-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
