pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4921.gce4ac6c
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4921.gce4ac6c-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4921.gce4ac6c/opencode-rune-git-0.0.0.dev.r4921.gce4ac6c-1-x86_64.pkg.tar.zst")
sha256sums=('a82478c68f5eed5b6c85891cb7e75880b6f92b460f7935bfb39b1d8feaae9285')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4921.gce4ac6c-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
