pkgname=opencode-git-bin
pkgver=2.6.4.r77.g380a71b
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.4.r77.g380a71b-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.4.r77.g380a71b/opencode-git-2.6.4.r77.g380a71b-1-x86_64.pkg.tar.zst")
sha256sums=('d2cc3b395249cb8542095979abc1a5fd9334896b1d0f76377cd73738f067f5ae')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.4.r77.g380a71b-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
