pkgname=opencode-git-bin
pkgver=2.6.5.r51.g8170c20
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.5.r51.g8170c20-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.5.r51.g8170c20/opencode-git-2.6.5.r51.g8170c20-1-x86_64.pkg.tar.zst")
sha256sums=('d6f39dc91ed858e1b1de072aaa59107054944445e08c68e98c50be7122be012d')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.5.r51.g8170c20-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
