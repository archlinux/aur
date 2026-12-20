pkgname=opencode-git-bin
pkgver=2.6.6.r223.g546cfd7
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r223.g546cfd7-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r223.g546cfd7/opencode-git-2.6.6.r223.g546cfd7-1-x86_64.pkg.tar.zst")
sha256sums=('8bb89d055699640bb96cd5a74af0ebb18024ff6042f46bff4e7aea3cb804d277')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r223.g546cfd7-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
