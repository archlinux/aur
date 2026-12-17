pkgname=opencode-git-bin
pkgver=2.5.1.r5974.g398b3f1
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5974.g398b3f1-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5974.g398b3f1/opencode-git-2.5.1.r5974.g398b3f1-1-x86_64.pkg.tar.zst")
sha256sums=('c4d8a190616d3e89575fb72ff95538b1011a95331695fd9972628bb0a708c73a')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5974.g398b3f1-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
