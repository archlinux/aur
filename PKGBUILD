pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4017.g3ce880f
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4017.g3ce880f-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4017.g3ce880f/opencode-rune-git-0.0.0.dev.r4017.g3ce880f-1-x86_64.pkg.tar.zst")
sha256sums=('5efaff06f94ace4375b74ec304cc86cbc6fa9b8b5d331cb296b7e33c062358aa')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4017.g3ce880f-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
