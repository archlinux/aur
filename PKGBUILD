pkgname=opencode-git-bin
pkgver=2.6.7.r309.g32b6188
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r309.g32b6188-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r309.g32b6188/opencode-git-2.6.7.r309.g32b6188-1-x86_64.pkg.tar.zst")
sha256sums=('795524a4cecfd76f21ba1ec76093688fd4f9aee6169669417ddefd16bf7ce4e4')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r309.g32b6188-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
