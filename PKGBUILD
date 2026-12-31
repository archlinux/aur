pkgname=opencode-git-bin
pkgver=2.7.0.r192.g736689f
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r192.g736689f-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r192.g736689f/opencode-git-2.7.0.r192.g736689f-1-x86_64.pkg.tar.zst")
sha256sums=('a9534d1ee430541846edd072c872a70a458302eb63fa17b15e952c5f9103166b')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r192.g736689f-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
