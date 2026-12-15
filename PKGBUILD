pkgname=opencode-desktop-git-bin
pkgver=2.5.1.dev.r5165.g7e4df8c
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.5.1.dev.r5166.g75515ab-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.5.1.dev.r5165.g7e4df8c/opencode-desktop-git-2.5.1.dev.r5166.g75515ab-1-x86_64.pkg.tar.zst")
sha256sums=('d27457f310a8b459274a3403811cc173cf45fda0faebbb7d7e5ad1b16d65cd2b')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.5.1.dev.r5166.g75515ab-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
