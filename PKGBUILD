pkgname=opencode-git-bin
pkgver=2.5.1.r5944.ga05ae30
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5945.g8500c0f-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5944.ga05ae30/opencode-git-2.5.1.r5945.g8500c0f-1-x86_64.pkg.tar.zst")
sha256sums=('993f382a382371227557b7d90109fdc4c0858b3386b17da07b8f0e36bda532f5')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5945.g8500c0f-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
