pkgname=opencode-desktop-git-bin
pkgver=2.6.0.dev.r5400.g72d9f4c
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.0.dev.r5401.ga684ed7-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.0.dev.r5400.g72d9f4c/opencode-desktop-git-2.6.0.dev.r5401.ga684ed7-1-x86_64.pkg.tar.zst")
sha256sums=('d13d29528e6880927e3b74fdc30683934332a05b0d9aa1619288f3628e867dcf')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.0.dev.r5401.ga684ed7-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
