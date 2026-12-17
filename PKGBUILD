pkgname=opencode-desktop-git-bin
pkgver=2.5.1.dev.r5351.gd782930
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.5.1.dev.r5352.g5d1e59c-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.5.1.dev.r5351.gd782930/opencode-desktop-git-2.5.1.dev.r5352.g5d1e59c-1-x86_64.pkg.tar.zst")
sha256sums=('b0d74398e3423203c13142bdf63019f5a3475a957f1088e397b9751c7cc75e29')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.5.1.dev.r5352.g5d1e59c-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
