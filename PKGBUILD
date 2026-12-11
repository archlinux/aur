pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4708.g1180081
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4708.g1180081-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4708.g1180081/opencode-rune-git-0.0.0.dev.r4708.g1180081-1-x86_64.pkg.tar.zst")
sha256sums=('2a9a2432695bdb4eafc079ede13b604601eca7340942a8431aef361c490d982e')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4708.g1180081-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
