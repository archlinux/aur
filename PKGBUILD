pkgname=opencode-git-bin
pkgver=2.5.1.r5977.g05aa443
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5977.g05aa443-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5977.g05aa443/opencode-git-2.5.1.r5977.g05aa443-1-x86_64.pkg.tar.zst")
sha256sums=('55aca233e5f805794c3d654abe5f979fd468faf545eb52cb1ab737d1ce11381b')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5977.g05aa443-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
