pkgname=opencode-git-bin
pkgver=2.7.0.r168.g83f72bb
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r168.g83f72bb-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r168.g83f72bb/opencode-git-2.7.0.r168.g83f72bb-1-x86_64.pkg.tar.zst")
sha256sums=('1b2acd2b5d323a9696d5a43f5597c070fdecba5f415aaa15c2113d28ae087fa9')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r168.g83f72bb-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
