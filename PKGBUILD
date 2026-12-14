pkgname=opencode-git-bin
pkgver=2.5.1.r5579.g1530d04
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5579.g1530d04-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5579.g1530d04/opencode-git-2.5.1.r5579.g1530d04-1-x86_64.pkg.tar.zst")
sha256sums=('c5f64762270cf51f324b46f81239a785bf2f2f209c68634116437be1c2e01902')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5579.g1530d04-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
