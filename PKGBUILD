# Maintainer: czyt <czytcn@gmail.com>

pkgname=bingspec-bin
pkgver=0.10.0
pkgrel=1
pkgdesc='Generate diagrams, specifications and pseudocode from compiled binaries'
arch=('x86_64' 'aarch64' 'armv7h' 'i686' 'ppc64le' 'riscv64')
url='https://github.com/Foadsf/binspec'
license=('MIT OR Apache-2.0')
provides=("binspec=$pkgver")
conflicts=('binspec')
options=('!strip' '!debug')

_release="$url/releases/download/v$pkgver"
source=("binspec-$pkgver-LICENSE-MIT::https://raw.githubusercontent.com/Foadsf/binspec/v$pkgver/LICENSE-MIT"
        "binspec-$pkgver-THIRD-PARTY-LICENSES.txt::$_release/THIRD-PARTY-LICENSES.txt")
sha256sums=('bdef684b69032f159429830ac23e591e114481178093ad918095e325a71d7d4a'
            'a0098de745927259542559f2713f6620bd99d040e8f29834fc8b4106c5913a15')
sha256sums_x86_64=('cdd5e0868704d7fd6f2fc8069484f350de8ef20d36f0c39f15c5b78b850f0502')
sha256sums_aarch64=('dcc8ab6b30ffc2e69b8a2024fb6244dcbed2c1a418b2c7958242b5dec36de42e')
sha256sums_armv7h=('fc549673f04b10e8a831816081774c49a8a8b3d0ffd75d4e00b1d01a81e6886d')
sha256sums_i686=('09ce382f05fe42192aad36942471ff6dd7ff623d34b308fa4e11219f066c2aa8')
sha256sums_ppc64le=('09e11c9781be97996188ca694adcf069326610df42e64b10cc08f76d676752c0')
sha256sums_riscv64=('23136ebefae25f5055736ab81cf9c35d60b750fe361e7df4d4d85bc47e51468e')
source_x86_64=("binspec-$pkgver-x86_64::$_release/binspec-linux-x86_64")
source_aarch64=("binspec-$pkgver-aarch64::$_release/binspec-linux-aarch64")
source_armv7h=("binspec-$pkgver-armv7h::$_release/binspec-linux-armv7")
source_i686=("binspec-$pkgver-i686::$_release/binspec-linux-i686")
source_ppc64le=("binspec-$pkgver-ppc64le::$_release/binspec-linux-ppc64le")
source_riscv64=("binspec-$pkgver-riscv64::$_release/binspec-linux-riscv64")

package() {
    install -Dm755 "binspec-$pkgver-$CARCH" "$pkgdir/usr/bin/binspec"
    local file
    for file in LICENSE-MIT THIRD-PARTY-LICENSES.txt; do
        install -Dm644 "binspec-$pkgver-$file" "$pkgdir/usr/share/licenses/$pkgname/$file"
    done
}
