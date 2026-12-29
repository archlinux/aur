pkgname=opencode-git-bin
pkgver=2.7.0.r42.g4e3782f
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r42.g4e3782f-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r42.g4e3782f/opencode-git-2.7.0.r42.g4e3782f-1-x86_64.pkg.tar.zst")
sha256sums=('d73c1699f4fb31080f7f762edf224726bc7cca84e0d9432e3e870b438f02a1e4')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r42.g4e3782f-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
