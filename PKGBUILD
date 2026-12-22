pkgname=opencode-git-bin
pkgver=2.6.7.r173.g4a8996e
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r173.g4a8996e-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r173.g4a8996e/opencode-git-2.6.7.r173.g4a8996e-1-x86_64.pkg.tar.zst")
sha256sums=('f6c92386f0492b7b770984ea3188c8dd35fc0dfc3820f20a40bb81eebdb3f429')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r173.g4a8996e-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
