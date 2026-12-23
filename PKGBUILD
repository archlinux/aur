# Maintainer: Arianne <arianne@arianne.dev>
# Maintainer: Elliott Fournier-Robert <elliott1447@gmail.com>

pkgname=octoberctl-bin
pkgver=1.4
pkgrel=2
sha256sums=('c80e971d81218c190293f2ec20bf70d9b538e973c65caa95b0137e1f474f21ad')
depends=(
    'git'
)

url='https://github.com/october-os/octoberctl'
pkgdesc='The official October Linux management utility'
arch=('x86_64')
license=('GPL-3.0-or-later')

_asset_name="octoberctl"
source=("${_asset_name}::https://github.com/october-os/octoberctl/releases/download/${pkgver}/${_asset_name}")

package() {
    install -d "${pkgdir}/usr/bin"
    install -m755 "${srcdir}/${_asset_name}" "${pkgdir}/usr/bin/${_asset_name}"
}
