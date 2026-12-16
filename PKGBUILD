pkgname=opencode-git-bin
pkgver=2.5.1.r5816.g48955ac
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5817.ge7d143c-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5816.g48955ac/opencode-git-2.5.1.r5817.ge7d143c-1-x86_64.pkg.tar.zst")
sha256sums=('6ba3216e1ad832614fa49131be7a4c740a2769f898398d5eed56177573ca6008')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5817.ge7d143c-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
