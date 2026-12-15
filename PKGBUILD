pkgname=opencode-desktop-git-bin
pkgver=0.0.0.dev.r5155.g06fce1b
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-0.0.0.dev.r5156.g8ee343a-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-0.0.0.dev.r5155.g06fce1b/opencode-desktop-git-0.0.0.dev.r5156.g8ee343a-1-x86_64.pkg.tar.zst")
sha256sums=('1002bbc73e1d06a8798e359c51e6dec7d2cb3b1da515658453f9d63944929e37')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-0.0.0.dev.r5156.g8ee343a-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
