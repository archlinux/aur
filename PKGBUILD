pkgname=opencode-git-bin
pkgver=2.6.7.r277.ga258b4a
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r277.ga258b4a-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r277.ga258b4a/opencode-git-2.6.7.r277.ga258b4a-1-x86_64.pkg.tar.zst")
sha256sums=('035795fbba343403660793c88f704c039943e8c71c699253c71fd7a50006dbeb')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r277.ga258b4a-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
