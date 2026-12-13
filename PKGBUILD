pkgname=opencode-git-bin
pkgver=2.5.1.r5425.g27c5682
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5425.g27c5682-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5425.g27c5682/opencode-git-2.5.1.r5425.g27c5682-1-x86_64.pkg.tar.zst")
sha256sums=('809713c2e6d32a3b89c12dd7098e68c8df4de1d356fd684bb69807aa2e1d3876')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5425.g27c5682-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
