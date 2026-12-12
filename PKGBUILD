pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4859.g531f9b0
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4860.g1d4220b-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4859.g531f9b0/opencode-rune-git-0.0.0.dev.r4860.g1d4220b-1-x86_64.pkg.tar.zst")
sha256sums=('b651b293361098578df1f0506359f3d6bff7a2ae88a796e1fbc2248a9b38e4a2')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4860.g1d4220b-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
