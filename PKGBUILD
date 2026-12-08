pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3890.g13061d4
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3890.g13061d4-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3890.g13061d4/opencode-rune-git-0.0.0.dev.r3890.g13061d4-1-x86_64.pkg.tar.zst")
sha256sums=('581e0c52f5054e5c45d4e59e6964a7a7da35bd8511eb40c8aa1b27832f758776')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3890.g13061d4-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
