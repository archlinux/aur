pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4684.g510b1be
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4684.g510b1be-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4684.g510b1be/opencode-rune-git-0.0.0.dev.r4684.g510b1be-1-x86_64.pkg.tar.zst")
sha256sums=('56af4bb3b50177d524e2cccb72f44551aedc463bfb8dc369494eb9b889d5667c')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4684.g510b1be-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
