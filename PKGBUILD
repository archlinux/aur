pkgname=opencode-git-bin
pkgver=2.5.1.r5525.g2dd5872
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5525.g2dd5872-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5525.g2dd5872/opencode-git-2.5.1.r5525.g2dd5872-1-x86_64.pkg.tar.zst")
sha256sums=('3b6473c40de3147684449adf603c1517e5606f7cffcf2b13f0eae045e14824b7')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5525.g2dd5872-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
