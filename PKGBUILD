pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4686.g198c46b
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4686.g198c46b-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4686.g198c46b/opencode-rune-git-0.0.0.dev.r4686.g198c46b-1-x86_64.pkg.tar.zst")
sha256sums=('27e69e733dfea9ca46a0655311c1880c0f86f52318e6899898cb339ed15a36e6')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4686.g198c46b-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
