pkgname=opencode-desktop-git-bin
pkgver=2.6.6.dev.r6395.ge77e773
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.6.dev.r6395.ge77e773-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.6.dev.r6395.ge77e773/opencode-desktop-git-2.6.6.dev.r6395.ge77e773-1-x86_64.pkg.tar.zst")
sha256sums=('d1fab4267a7c58a60345e6a5d14076f14d8ffcfacca94af9bebf5e165109c200')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.6.dev.r6395.ge77e773-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
