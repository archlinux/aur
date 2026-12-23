pkgname=opencode-git-bin
pkgver=2.6.7.r236.g48a36e0
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r236.g48a36e0-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r236.g48a36e0/opencode-git-2.6.7.r236.g48a36e0-1-x86_64.pkg.tar.zst")
sha256sums=('9de4969388dd28363c6c1bc82bfa6d6e6ee6eb1632cb2a51c755400789495c36')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r236.g48a36e0-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
