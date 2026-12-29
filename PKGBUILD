pkgname=opencode-desktop-git-bin
pkgver=2.7.0.dev.r7138.gdfe6130
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.7.0.dev.r7138.gdfe6130-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.7.0.dev.r7138.gdfe6130/opencode-desktop-git-2.7.0.dev.r7138.gdfe6130-1-x86_64.pkg.tar.zst")
sha256sums=('ebd32447acb84554d5b1d4a588c249b82262bb14172a30f2a8bbf66dcdb98cfe')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.7.0.dev.r7138.gdfe6130-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
