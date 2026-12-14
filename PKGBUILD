pkgname=opencode-git-bin
pkgver=2.5.1.r5543.g9fab95d
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5543.g9fab95d-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5543.g9fab95d/opencode-git-2.5.1.r5543.g9fab95d-1-x86_64.pkg.tar.zst")
sha256sums=('1c29750f507788ad0783ca238ff284c6b37d8b163969f5c3c113bde21f66d313')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5543.g9fab95d-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
