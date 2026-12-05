# Maintainer: Mikołaj <mikolaj.q@wp.pl>

pkgname=nudl-bin
pkgver=1.4.0
pkgrel=1
pkgdesc="Unofficial downloader for Hyundai, Kia and Genesis (HMG) infotainment navigation firmware (precompiled binary)"
arch=('x86_64' 'aarch64')
url="https://github.com/chenxiaolong/nudl"
license=('GPL-3.0-only')
provides=('nudl')
conflicts=('nudl')
makedepends=('openssh')
options=('!strip')

source_x86_64=(
  "$pkgname-$pkgver-x86_64.zip::https://github.com/chenxiaolong/nudl/releases/download/v$pkgver/nudl-$pkgver-x86_64-unknown-linux-musl.zip"
  "$pkgname-$pkgver-x86_64.ssh-sig::https://github.com/chenxiaolong/nudl/releases/download/v$pkgver/nudl-$pkgver-x86_64-unknown-linux-musl.zip.sig"
)
sha256sums_x86_64=('2086560bb7222901d1491bc555676b72ce98d2d8421caa6368ff47ca95782b0f'
                   'bee9b6c83f8fcf52b801e5a2d497166bc6fa666cdb81076b254cbc464bac8b85')
sha256sums_aarch64=('ff6858e819a0e12ffffbb46b4086554d9b9ea041791018f06ecc33f016690c6f'
                    'ff7cf868f5277a0d8e82c11b870a22d406b9fd1f82141d2f3afcb49e1a387205')

source_aarch64=(
  "$pkgname-$pkgver-aarch64.zip::https://github.com/chenxiaolong/nudl/releases/download/v$pkgver/nudl-$pkgver-aarch64-unknown-linux-musl.zip"
  "$pkgname-$pkgver-aarch64.ssh-sig::https://github.com/chenxiaolong/nudl/releases/download/v$pkgver/nudl-$pkgver-aarch64-unknown-linux-musl.zip.sig"
)

prepare() {
  # Weryfikacja podpisu SSH wydania (klucz opublikowany przez autora w
  # https://github.com/chenxiaolong/chenxiaolong/blob/master/VERIFY_SSH_SIGNATURES.md).
  # Rozszerzenie pliku podpisu celowo nie kończy się na ".sig", żeby makepkg
  # nie próbował weryfikować go automatycznie jako podpisu PGP.
  echo "chenxiaolong ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIDOe6/tBnO7xZhAWXRj3ApUYgn+XZ0wnQiXM8B7tPgv4" > chenxiaolong_trusted_keys
  ssh-keygen -Y verify -f chenxiaolong_trusted_keys -I chenxiaolong -n file \
    -s "$pkgname-$pkgver-$CARCH.ssh-sig" < "$pkgname-$pkgver-$CARCH.zip"
}

package() {
  install -Dm0755 nudl "$pkgdir/usr/bin/nudl"
  install -Dm0644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm0644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
