pkgname=opencode-desktop-git-bin
pkgver=2.6.3.dev.r5667.gae2fe1d
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.3.dev.r5667.gae2fe1d-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.3.dev.r5667.gae2fe1d/opencode-desktop-git-2.6.3.dev.r5667.gae2fe1d-1-x86_64.pkg.tar.zst")
sha256sums=('652cea192684ec32eb1edfc391913a7e01103375cfedaf0b76322a50c419a5f0')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.3.dev.r5667.gae2fe1d-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
