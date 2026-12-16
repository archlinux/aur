pkgname=opencode-git-bin
pkgver=2.5.1.r5854.g9def4f9
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5854.g9def4f9-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5854.g9def4f9/opencode-git-2.5.1.r5854.g9def4f9-1-x86_64.pkg.tar.zst")
sha256sums=('2754ba858b9195024ebb9a34317860875c1c0380af9749f40acc0fbc3184421a')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5854.g9def4f9-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
