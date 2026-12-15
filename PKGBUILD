pkgname=opencode-desktop-git-bin
pkgver=0.0.0.dev.r5092.g62dcf58
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-0.0.0.dev.r5094.g1a0b2ab-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-0.0.0.dev.r5092.g62dcf58/opencode-desktop-git-0.0.0.dev.r5094.g1a0b2ab-1-x86_64.pkg.tar.zst")
sha256sums=('f017ba31aa66880d441e0f2f97e148339d702f94fa245f7688bd11ff3658cb9c')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-0.0.0.dev.r5094.g1a0b2ab-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
