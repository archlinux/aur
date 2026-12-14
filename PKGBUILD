pkgname=opencode-git-bin
pkgver=2.5.1.r5468.gb104c35
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5468.gb104c35-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5468.gb104c35/opencode-git-2.5.1.r5468.gb104c35-1-x86_64.pkg.tar.zst")
sha256sums=('34583cb6e552aaa7482ef945cdce786b8c91a1ff5be528e6cae523944c3223f9')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5468.gb104c35-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
