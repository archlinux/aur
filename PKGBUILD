pkgname=opencode-desktop-git-bin
pkgver=2.6.4.dev.r6026.g9dae93b
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.4.dev.r6026.g9dae93b-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.4.dev.r6026.g9dae93b/opencode-desktop-git-2.6.4.dev.r6026.g9dae93b-1-x86_64.pkg.tar.zst")
sha256sums=('0f678b7bdd83d00cca083b5ce72f0badecda7c29f60663028d16c14ddb39edcf')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.4.dev.r6026.g9dae93b-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
