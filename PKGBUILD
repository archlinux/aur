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
sha256sums=('8d944ed13c469a5c7f7dda91cfdb8ff9f00a6acaff32f971888e03c09fb85384')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r192.g736689f-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
