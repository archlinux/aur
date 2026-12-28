pkgname=opencode-git-bin
pkgver=2.6.7.r633.g54eb25c
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r633.g54eb25c-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r633.g54eb25c/opencode-git-2.6.7.r633.g54eb25c-1-x86_64.pkg.tar.zst")
sha256sums=('63f87f0cac9097c89d673a75893cfd4a5db8059002b2cb2cad7766ba234fd2f5')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r633.g54eb25c-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
