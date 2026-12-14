pkgname=opencode-git-bin
pkgver=2.5.1.r5567.g075ff28
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5567.g075ff28-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5567.g075ff28/opencode-git-2.5.1.r5567.g075ff28-1-x86_64.pkg.tar.zst")
sha256sums=('96d8031641f6b2b48865e98a48ab45cd9628c1db3d1b64bcec634d412f7fed31')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5567.g075ff28-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
