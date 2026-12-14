pkgname=opencode-git-bin
pkgver=2.5.1.r5454.gfd04b49
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5454.gfd04b49-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5454.gfd04b49/opencode-git-2.5.1.r5454.gfd04b49-1-x86_64.pkg.tar.zst")
sha256sums=('d618cd00a6994b3ed140628276333cc7341eeeb14a0937475e7a663c2b76766d')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5454.gfd04b49-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
