pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4418.g4344c5e
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4419.gb7d04ac-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4418.g4344c5e/opencode-rune-git-0.0.0.dev.r4419.gb7d04ac-1-x86_64.pkg.tar.zst")
sha256sums=('314c493127e7ef3278f7a47c757b0f3457e30cacad4ec2a6d53676f4eeb274da')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4419.gb7d04ac-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
