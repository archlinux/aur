pkgname=opencode-git-bin
pkgver=2.6.7.r181.geb73779
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r181.geb73779-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r181.geb73779/opencode-git-2.6.7.r181.geb73779-1-x86_64.pkg.tar.zst")
sha256sums=('4001e85f4a944e2610146cbd2d608aca30bf8ee684cf344b6848107805146693')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r181.geb73779-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
