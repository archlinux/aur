pkgname=opencode-git-bin
pkgver=2.7.0.r161.g1e7bf77
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r161.g1e7bf77-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r161.g1e7bf77/opencode-git-2.7.0.r161.g1e7bf77-1-x86_64.pkg.tar.zst")
sha256sums=('0639e2dacd8cb2feea285e55eca5daba7d79d70d3cd548ec4ddcee713de77d66')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r161.g1e7bf77-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
