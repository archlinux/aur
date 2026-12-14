pkgname=opencode-desktop-git-bin
pkgver=0.0.0.dev.r5015.g681f523
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-0.0.0.dev.r5015.g681f523-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-0.0.0.dev.r5015.g681f523/opencode-desktop-git-0.0.0.dev.r5015.g681f523-1-x86_64.pkg.tar.zst")
sha256sums=('edf19994de8ab2e0535d878e187f8c6024498f21f819e4737257f0e6be008dd7')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-0.0.0.dev.r5015.g681f523-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
