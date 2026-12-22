pkgname=opencode-git-bin
pkgver=2.6.7.r68.g31da888
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r68.g31da888-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r68.g31da888/opencode-git-2.6.7.r68.g31da888-1-x86_64.pkg.tar.zst")
sha256sums=('ae81f92392a41cb30fa917bd9928c751dacc7a4fdd9daa288169708460479d56')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r68.g31da888-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
