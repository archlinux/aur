pkgname=opencode-desktop-git-bin
pkgver=2.6.4.dev.r5791.g3ec359f
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.4.dev.r5791.g3ec359f-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.4.dev.r5791.g3ec359f/opencode-desktop-git-2.6.4.dev.r5791.g3ec359f-1-x86_64.pkg.tar.zst")
sha256sums=('15b1a11a0485a7d5ac66b8075ddd03fd6f94a26b9e09b5b3b108990e219a6998')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.4.dev.r5791.g3ec359f-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
