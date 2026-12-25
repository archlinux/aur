# Maintainer: RamazanBerk <119219364+RamazanBerk20@users.noreply.github.com>
pkgname=erazer-control-bin
pkgver=0.1.1
pkgrel=1
pkgdesc="Keyboard RGB lighting app and 'erazer' CLI for the Medion Erazer Beast 18 X1 (unofficial, prebuilt)"
arch=('x86_64')
url="https://github.com/RamazanBerk20/erazer-beast-linux"
license=('MIT')
depends=('qt6-base' 'libxkbcommon' 'hicolor-icon-theme' 'gcc-libs' 'glibc')
optdepends=('nvidia-utils: GPU and VRAM usage in the system overview')
provides=("erazer-control=$pkgver")
conflicts=('erazer-control')
source=("$url/releases/download/v$pkgver/erazer-control-$pkgver-x86_64.tar.gz")
sha256sums=('db7f7e5a8434a3129e52b5921c86c25db50f2ac53a96289d91564db69d9e84d1')

package() {
  cd "erazer-control-$pkgver-x86_64"
  cp -a usr "$pkgdir/"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
