pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3846.g449bc4a
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3846.g449bc4a-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3846.g449bc4a/opencode-rune-git-0.0.0.dev.r3846.g449bc4a-1-x86_64.pkg.tar.zst")
sha256sums=('af06c7aa4dddf1327fdcd3c4258f73ed9ef7a784aed60bf82fd7317d402220ac')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3846.g449bc4a-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
