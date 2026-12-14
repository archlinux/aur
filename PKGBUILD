pkgname=opencode-desktop-git-bin
pkgver=0.0.0.dev.r5053.g6e77b79
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-0.0.0.dev.r5053.g6e77b79-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-0.0.0.dev.r5053.g6e77b79/opencode-desktop-git-0.0.0.dev.r5053.g6e77b79-1-x86_64.pkg.tar.zst")
sha256sums=('d5599e1aa8de44f9c6bb209672d7c13fe462f7048a8a52e1bd2d93741bff51e6')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-0.0.0.dev.r5053.g6e77b79-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
