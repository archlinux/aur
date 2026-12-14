pkgname=opencode-desktop-git-bin
pkgver=0.0.0.dev.r5000.gedeab26
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-0.0.0.dev.r5000.gedeab26-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-0.0.0.dev.r5000.gedeab26/opencode-desktop-git-0.0.0.dev.r5000.gedeab26-1-x86_64.pkg.tar.zst")
sha256sums=('631499bc94d4a1afbc70b0f7450141da39ffff5abb7b0538b6aa7d5554f50990')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-0.0.0.dev.r5000.gedeab26-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
