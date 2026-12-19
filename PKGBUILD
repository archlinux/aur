# Contributor: Asger Hautop Drewsen <asger@tyilo.com>
# Maintainer: tee < teeaur at duck dot com >

pkgname=cosmocc-bin
pkgver=5.1.0
pkgrel=1
pkgdesc="cosmopolitan toolchain: build-once run-anywhere c library"
arch=('x86_64' 'aarch64')
url="https://justine.lol/cosmopolitan"
license=(ISC)
options=('!strip')
_src1="$url/cosmocc-$pkgver.zip"
_src2="https://cosmo.zip/pub/cosmocc/cosmocc-$pkgver.zip"
_src3="https://github.com/jart/cosmopolitan/releases/download/$pkgver/cosmocc-$pkgver.zip"
source=($_src2 "bin-wrapper")
noextract=("cosmocc-$pkgver.zip")
b2sums=('7846dd12bc0c3e45bf9a86c0bfa1b86a875f6b2fee6c1b2ab0d656e81c65195cbf25431a975f59bd9ef2e7fadaacba2d5a5b97f4e7428b7aebcdd5a4c6ad1fbd'
        '9ff7caf6d3f32f298cf16d8201aeece737847895fb46a8f3ab2c6eeed822b1ba687dbd18632c490214adda1a061264ad349709165f87efa3d171e58a1e33bb5e')

package() {
  install -dm755 "$pkgdir/opt/cosmocc/"
  bsdtar -C"$pkgdir/opt/cosmocc" -xf "$srcdir/cosmocc-$pkgver.zip"
  chmod -R 755 "$pkgdir/opt"

  install -dm755 "$pkgdir/usr/bin"
  cd "$pkgdir/opt/cosmocc/bin"
  for bin in cosmo* aarch64-* x86_64-*; do
    install -Dm755 "$srcdir/bin-wrapper" "$pkgdir/usr/bin/$bin" 
  done
}
