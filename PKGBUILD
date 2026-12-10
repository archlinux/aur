pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4435.g71d1775
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4437.g097a7cc-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4435.g71d1775/opencode-rune-git-0.0.0.dev.r4437.g097a7cc-1-x86_64.pkg.tar.zst")
sha256sums=('38b93dc97fd3dc0e7a96d5798707162f80bfc9a1b9e6ebd83813d43aaa35e8a6')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4437.g097a7cc-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
