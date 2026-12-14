pkgname=opencode-desktop-git-bin
pkgver=0.0.0.dev.r4994.ga1c800a
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-0.0.0.dev.r4994.ga1c800a-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-0.0.0.dev.r4994.ga1c800a/opencode-desktop-git-0.0.0.dev.r4994.ga1c800a-1-x86_64.pkg.tar.zst")
sha256sums=('90a38b2cbfc9c5f96fd426ef08522d760c6a0b2f7cc8ef0b468eddf8be3a1a94')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-0.0.0.dev.r4994.ga1c800a-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
