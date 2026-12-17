pkgname=opencode-git-bin
pkgver=2.5.1.r5982.g9ae1207
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5982.g9ae1207-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5982.g9ae1207/opencode-git-2.5.1.r5982.g9ae1207-1-x86_64.pkg.tar.zst")
sha256sums=('b8bbd698096ed44bdafb2eeb3d90223f0aaa25173293ff44b67bd94d242ae496')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5982.g9ae1207-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
