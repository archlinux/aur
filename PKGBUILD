pkgname=opencode-desktop-git-bin
pkgver=0.0.0.dev.r4964.gd8f936e
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-0.0.0.dev.r4964.gd8f936e-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-0.0.0.dev.r4964.gd8f936e/opencode-desktop-git-0.0.0.dev.r4964.gd8f936e-1-x86_64.pkg.tar.zst")
sha256sums=('7b17c43113fe5163c09c548bd2b6cc4b8062de2414f9e5d4fd09d30a26027e6f')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-0.0.0.dev.r4964.gd8f936e-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
