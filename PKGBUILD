pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4329.gbed9f0a
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4330.g9c0c42c-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4329.gbed9f0a/opencode-rune-git-0.0.0.dev.r4330.g9c0c42c-1-x86_64.pkg.tar.zst")
sha256sums=('bc731ec33fce9c8deadb198d05631b7f6ec95f8be13e7c174301fd12c17dc8d3')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4330.g9c0c42c-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
