pkgname=opencode-git-bin
pkgver=2.6.7.r134.g88237ac
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r134.g88237ac-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r134.g88237ac/opencode-git-2.6.7.r134.g88237ac-1-x86_64.pkg.tar.zst")
sha256sums=('b351e7dbfee4827aa697911da59e1185e787df30890f7a68510f69945b278f07')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r134.g88237ac-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
