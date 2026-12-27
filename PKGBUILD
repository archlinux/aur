pkgname=opencode-git-bin
pkgver=2.6.7.r466.g87cd485
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r466.g87cd485-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r466.g87cd485/opencode-git-2.6.7.r466.g87cd485-1-x86_64.pkg.tar.zst")
sha256sums=('7138c0175c1b7c6fd0c8e925300f9b5ccd500060b23e9a77d0333ff295aeed30')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r466.g87cd485-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
