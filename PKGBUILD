pkgname=opencode-git-bin
pkgver=2.6.6.r285.gcccacf1
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r285.gcccacf1-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r285.gcccacf1/opencode-git-2.6.6.r285.gcccacf1-1-x86_64.pkg.tar.zst")
sha256sums=('50aeec9ab6be06ffa925eb955fe7ea111488bc6327cdccfde5c53d4ea27605e3')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r285.gcccacf1-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
