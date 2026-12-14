# Maintainer: Michael Gallo <github@michaelgallo.dev>
# Contributor: Amolith <amolith@secluded.site>
# Contributor: chrisx8 <info+aur@chrisx.xyz>
pkgname="backblaze-b2-bin"
pkgver=5.0.4
pkgrel=2
pkgdesc="Backblaze B2 Command Line Client"
arch=('x86_64' 'aarch64')
url="https://github.com/Backblaze/B2_Command_Line_Tool"
license=('MIT')
provides=("${pkgname%-bin}=${pkgver}")
conflicts=("${pkgname%-bin}")
install="${pkgname}.install"
options=('!strip' '!debug')

source=("${pkgname}-LICENSE-${pkgver}"::"${url}/raw/v${pkgver}/LICENSE")
source_x86_64=("b2-linux-x86_64-${pkgver}"::"${url}/releases/download/v${pkgver}/b2-linux")
source_aarch64=("b2-linux-aarch64-${pkgver}"::"${url}/releases/download/v${pkgver}/b2-linux-aarch64")
b2sums=('23956728ea948c3a425d2bda09099d9d1790c8ff42f329b6736a06d0bbae37f4d414bccadc68672ebc7facae5d74b01d42f302aafa6ed095c41c6513d1f1a40d')
b2sums_x86_64=('4e104338d96036946e6e6e02e4c1eaa1ff5541e1d2fbf4d5537c0e7e9244952caa051ee3aae6213219fc0e544bb5f3a14708f123e1d92bfa2600480b9c30a338')
b2sums_aarch64=('513d46f8dcf5bb3734c32699d61907d7a5cf3d932f035861d61fa683feeb8e3d8bdeda2fd5c0b8134f722e375735eec3264646728ca3a6c1b73b85f714063483')

package() {
  install -Dm755 "b2-linux-${CARCH}-${pkgver}" "$pkgdir/usr/bin/bbb2"
  ln -s bbb2 "$pkgdir/usr/bin/backblaze-b2"
  install -Dm644 "${pkgname}-LICENSE-${pkgver}" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
