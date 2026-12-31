pkgname=opencode-git-bin
pkgver=2.7.0.r228.g01ee7cf
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r228.g01ee7cf-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r228.g01ee7cf/opencode-git-2.7.0.r228.g01ee7cf-1-x86_64.pkg.tar.zst")
sha256sums=('6d0f67455c2f919c77ea43639b28dee061ef7c1ed6b593f51477f66daba3db68')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r228.g01ee7cf-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
