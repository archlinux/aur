pkgname=opencode-git-bin
pkgver=2.6.6.r188.gae22059
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r188.gae22059-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r188.gae22059/opencode-git-2.6.6.r188.gae22059-1-x86_64.pkg.tar.zst")
sha256sums=('af68da2bcc96ed749eb936e6e05838d25ef94bedf90bd27159323d272b5b677b')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r188.gae22059-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
