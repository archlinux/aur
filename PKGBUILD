pkgname=opencode-git-bin
pkgver=2.7.0.r80.gdc44f92
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r80.gdc44f92-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r80.gdc44f92/opencode-git-2.7.0.r80.gdc44f92-1-x86_64.pkg.tar.zst")
sha256sums=('04cd2f534e029d5861bfcc4176c104f01fb920625d0b42c43e90501a424c0587')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r80.gdc44f92-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
