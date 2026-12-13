pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4889.g53a9ae9
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4889.g53a9ae9-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4889.g53a9ae9/opencode-rune-git-0.0.0.dev.r4889.g53a9ae9-1-x86_64.pkg.tar.zst")
sha256sums=('5e784da3552ca58714c737d55ab06d4e3911e2659764f2a7e820d77380618f76')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4889.g53a9ae9-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
