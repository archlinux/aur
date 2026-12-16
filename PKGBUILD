pkgname=opencode-git-bin
pkgver=2.5.1.r5879.g1af0071
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5879.g1af0071-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5879.g1af0071/opencode-git-2.5.1.r5879.g1af0071-1-x86_64.pkg.tar.zst")
sha256sums=('166ef5f0422f0ab6bd290406cd1741b8451486c6658c5deb2e35473fce56f69d')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5879.g1af0071-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
