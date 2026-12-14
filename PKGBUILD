pkgname=opencode-git-bin
pkgver=2.5.1.r5462.g24b6aa3
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5462.g24b6aa3-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5462.g24b6aa3/opencode-git-2.5.1.r5462.g24b6aa3-1-x86_64.pkg.tar.zst")
sha256sums=('152d3077e80ada53660dc1493bcecacf2adb982d550c6f75034e6b2c1e9f1e16')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5462.g24b6aa3-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
