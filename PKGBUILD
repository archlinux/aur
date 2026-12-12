pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4812.ge7f3a2f
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4812.ge7f3a2f-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4812.ge7f3a2f/opencode-rune-git-0.0.0.dev.r4812.ge7f3a2f-1-x86_64.pkg.tar.zst")
sha256sums=('14968bd0a6bb0b1631a8e3607241afe58e6dbf1dbb7b77a677e58b65ac5281ff')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4812.ge7f3a2f-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
