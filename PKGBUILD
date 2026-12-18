pkgname=opencode-git-bin
pkgver=2.6.3.r224.g43d79d5
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.3.r224.g43d79d5-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.3.r224.g43d79d5/opencode-git-2.6.3.r224.g43d79d5-1-x86_64.pkg.tar.zst")
sha256sums=('8abd1184e1914daefc5f2a5fddd3363e0708c80a497e169b2190236524e9fd2f')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.3.r224.g43d79d5-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
