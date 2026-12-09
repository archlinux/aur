pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4154.g96f9695
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4154.g96f9695-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4154.g96f9695/opencode-rune-git-0.0.0.dev.r4154.g96f9695-1-x86_64.pkg.tar.zst")
sha256sums=('d360662ba7cd4c509a066893ac85b893a3ce57811767e8e94bd126f934f8aa62')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4154.g96f9695-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
