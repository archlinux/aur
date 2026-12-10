pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4169.g8520ec2
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4171.g1b53246-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4169.g8520ec2/opencode-rune-git-0.0.0.dev.r4171.g1b53246-1-x86_64.pkg.tar.zst")
sha256sums=('aa4e9ced7a3ff42f45ceb3ab41b77d84c83ecc6addbe17a49c775073ddb6271c')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4171.g1b53246-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
