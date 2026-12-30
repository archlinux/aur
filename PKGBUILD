pkgname=opencode-git-bin
pkgver=2.7.0.r91.g344eb02
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r91.g344eb02-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r91.g344eb02/opencode-git-2.7.0.r91.g344eb02-1-x86_64.pkg.tar.zst")
sha256sums=('939cdbbf42fc1a81c3d60e1b233f5c6b11463bc8baab0021f027ae8ddbbba241')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r91.g344eb02-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
