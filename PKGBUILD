pkgname=opencode-git-bin
pkgver=2.6.4.r225.g4e9d47c
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.4.r225.g4e9d47c-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.4.r225.g4e9d47c/opencode-git-2.6.4.r225.g4e9d47c-1-x86_64.pkg.tar.zst")
sha256sums=('200c89aa9529c01be68772566f93ff11c102c6abe90f6ed967c0a6799a747ef9')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.4.r225.g4e9d47c-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
