pkgname=opencode-git-bin
pkgver=2.5.1.r5563.g712a85d
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5564.ge94c291-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5563.g712a85d/opencode-git-2.5.1.r5564.ge94c291-1-x86_64.pkg.tar.zst")
sha256sums=('9204046e9b5a3ce3113a648b0c4d6e2e871d0569bdb284c67ccb32dbe94fcd00')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5564.ge94c291-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
