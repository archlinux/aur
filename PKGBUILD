pkgname=opencode-git-bin
pkgver=2.6.6.r630.ge17d134
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r630.ge17d134-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r630.ge17d134/opencode-git-2.6.6.r630.ge17d134-1-x86_64.pkg.tar.zst")
sha256sums=('5715142bad4a9283a6c56eabcde41ed6ed1adff1192888c123c1096147dc5c15')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r630.ge17d134-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
