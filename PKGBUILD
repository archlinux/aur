pkgname=opencode-desktop-git-bin
pkgver=2.7.0.dev.r7187.g889ca42
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.7.0.dev.r7187.g889ca42-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.7.0.dev.r7187.g889ca42/opencode-desktop-git-2.7.0.dev.r7187.g889ca42-1-x86_64.pkg.tar.zst")
sha256sums=('3510f8ea353fd0f7f66a8bef85bf8e6c6c089f9354aafd38c48e4361f7b94f7f')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.7.0.dev.r7187.g889ca42-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
