pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4578.gb7a236c
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4579.g4668075-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4578.gb7a236c/opencode-rune-git-0.0.0.dev.r4579.g4668075-1-x86_64.pkg.tar.zst")
sha256sums=('2beffee3c7fbc50d52edab3763b02ae3ced6ca220987a5f96aa029ef2459b7e0')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4579.g4668075-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
