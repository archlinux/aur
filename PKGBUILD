pkgname=opencode-desktop-git-bin
pkgver=2.6.6.dev.r6262.gbd366cb
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.6.dev.r6262.gbd366cb-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.6.dev.r6262.gbd366cb/opencode-desktop-git-2.6.6.dev.r6262.gbd366cb-1-x86_64.pkg.tar.zst")
sha256sums=('c09183f10fdab3f0e2646999dccd2f1ae7055db65df423e92983bcd9bd5b46c8')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.6.dev.r6262.gbd366cb-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
