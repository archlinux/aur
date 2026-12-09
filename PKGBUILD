pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4066.g85e1c4b
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4068.g4403c57-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4066.g85e1c4b/opencode-rune-git-0.0.0.dev.r4068.g4403c57-1-x86_64.pkg.tar.zst")
sha256sums=('73a60d210382fb25c4e2b1c80c11ecc70e630e795e8317a79b4f853f1ad24614')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4068.g4403c57-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
