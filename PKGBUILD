pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4590.g9dce114
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4590.g9dce114-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4590.g9dce114/opencode-rune-git-0.0.0.dev.r4590.g9dce114-1-x86_64.pkg.tar.zst")
sha256sums=('70d5ea3902bbea910cb2ed863c69b8ff9492c8a2255256e041221889c3b5e8be')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4590.g9dce114-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
