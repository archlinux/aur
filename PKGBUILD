# Maintainer: Matthias Puchstein <matthias at puchstein dot lu>
#
# The release workflow (.gitea/workflows/release.yml) fills in pkgver and
# b2sums from the tag it builds and pushes this to the AUR. This file is the
# one source of truth: an edit made on the AUR side is overwritten.

pkgname=owlpolkit-bin
_pkgname=owlpolkit
pkgver=0.2.0
pkgrel=1
pkgdesc='Polkit authentication agent for the owl desktop: a layer-shell card whose dot row never shows the password length (prebuilt)'
arch=(x86_64)
url='https://somegit.dev/Owlibou/owlpolkit'
license=(GPL-3.0-or-later MIT)
depends=(gcc-libs glibc libxkbcommon polkit)
optdepends=('otf-geist-mono-nerd: the font the design is drawn in')
provides=("$_pkgname")
conflicts=("$_pkgname")
# The prebuilt binary is a release build without debug info; without this
# makepkg splits its symbols into an owlpolkit-bin-debug nobody needs.
options=(!debug)
source=("$url/releases/download/v$pkgver/$_pkgname-$pkgver-x86_64-linux.tar.gz")
b2sums=('f468312262d881cb0f1f8b9668f37a51dbaefae516a4e0759d39dfa1d0c33eeeda79fbf865fc01f58a6deab80204d6d962db0cb99f58dad9803b861d145671aa')

package() {
  cd "$_pkgname-$pkgver-x86_64-linux"
  install -Dm755 owlpolkit "$pkgdir/usr/bin/owlpolkit"
  install -Dm644 owlpolkit.service "$pkgdir/usr/lib/systemd/user/owlpolkit.service"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 Apex-MIT.txt "$pkgdir/usr/share/licenses/$pkgname/Apex-MIT.txt"
  install -Dm644 THIRD-PARTY-NOTICES.txt "$pkgdir/usr/share/licenses/$pkgname/THIRD-PARTY-NOTICES.txt"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$_pkgname/README.md"
}
