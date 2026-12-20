pkgname=opencode-git-bin
pkgver=2.6.4.r466.gc337f9a
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.4.r466.gc337f9a-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.4.r466.gc337f9a/opencode-git-2.6.4.r466.gc337f9a-1-x86_64.pkg.tar.zst")
sha256sums=('59c2be8c907a139a4735cf8e0992d5e8b6f2c00eb85f27f26f943fb0ac9626e0')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.4.r466.gc337f9a-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
