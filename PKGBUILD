pkgname=opencode-git-bin
pkgver=2.5.1.r5608.g7f8f9cb
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5608.g7f8f9cb-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5608.g7f8f9cb/opencode-git-2.5.1.r5608.g7f8f9cb-1-x86_64.pkg.tar.zst")
sha256sums=('49ee11caddf5454c60e5377f6ccaec0e4b1c04e61b0a1a7d44318fc1b4e6018c')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5608.g7f8f9cb-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
