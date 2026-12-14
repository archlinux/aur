pkgname=opencode-desktop-git-bin
pkgver=0.0.0.dev.r5065.gc29324d
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-0.0.0.dev.r5068.g51a79e9-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-0.0.0.dev.r5065.gc29324d/opencode-desktop-git-0.0.0.dev.r5068.g51a79e9-1-x86_64.pkg.tar.zst")
sha256sums=('fe578f0a9370ea90931e9b93df56b837bb0cb16836bb2a9af7b4d6fadc1d7b61')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-0.0.0.dev.r5068.g51a79e9-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
