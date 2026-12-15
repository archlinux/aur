pkgname=opencode-git-bin
pkgver=2.5.1.r5707.g31b127d
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5707.g31b127d-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5707.g31b127d/opencode-git-2.5.1.r5707.g31b127d-1-x86_64.pkg.tar.zst")
sha256sums=('f3cfbc7cf4162f1e9f688ec53315f6050e89452fc271a0ec7955cd041b6d9145')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5707.g31b127d-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
