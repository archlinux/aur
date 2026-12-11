pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4603.gccb9425
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4605.g40867e0-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4603.gccb9425/opencode-rune-git-0.0.0.dev.r4605.g40867e0-1-x86_64.pkg.tar.zst")
sha256sums=('8adc12e52de35450ec5f4ec20fe71632be69bb36d841a2e81b18d59a18701f9e')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4605.g40867e0-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
