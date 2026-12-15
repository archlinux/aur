pkgname=opencode-git-bin
pkgver=2.5.1.r5678.gb476567
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5678.gb476567-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5678.gb476567/opencode-git-2.5.1.r5678.gb476567-1-x86_64.pkg.tar.zst")
sha256sums=('c377660fc816406b8e9e25f6a1f8b39179d4928ed0665850a53666e4729a60e8')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5678.gb476567-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
