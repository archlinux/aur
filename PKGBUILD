pkgname=opencode-git-bin
pkgver=2.6.7.r306.g9f6d91d
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r306.g9f6d91d-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r306.g9f6d91d/opencode-git-2.6.7.r306.g9f6d91d-1-x86_64.pkg.tar.zst")
sha256sums=('dff85dfe4a7cff75fb4abf49e171aeade7b6013c5bdf5567bdc82309c76b9e22')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r306.g9f6d91d-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
