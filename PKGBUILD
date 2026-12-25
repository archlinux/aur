# Maintainers: kmz <valesail7@gmail.com>; Fang Erjing <szdytom@qq.com>
pkgname=kd-bin
pkgver=0.1.0
pkgrel=1
pkgdesc="A crystal clean command-line dictionary."
arch=('x86_64' 'aarch64')
url="https://github.com/Karmenzind/kd"
license=('MIT')
# The release binaries are already stripped and carry no debug information.
options=('!strip' '!debug')
depends=()
provides=('kd')
conflicts=('kd')

source=('LICENSE' 'kd-server.service')
sha256sums=('01fc1f8f20ef852628985a6fdb862fadd1c2f3b438cd3104c6a8e724bc16986a'
            '9c2871baf2ae2586b1c8bd97c0a8d5ba49647393b3c52e37d99ed81d1e49b5e6')

source_x86_64=("kd-${pkgver}::https://github.com/Karmenzind/kd/releases/download/v${pkgver}/kd_linux_amd64")
source_aarch64=("kd-${pkgver}::https://github.com/Karmenzind/kd/releases/download/v${pkgver}/kd_linux_arm64")

sha256sums_x86_64=('4117ae296de00461151972b1d882f7e1c8420cc46f3b96fcc225d76ebb67e664')
sha256sums_aarch64=('2aade31f6b2f6d441c816d4071ad914b7529706e463e2d9fc4be3ef56c7d110d')

package() {
    cd "$srcdir"
    install -Dm755 "kd-${pkgver}" "$pkgdir/usr/bin/kd"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 kd-server.service "$pkgdir/usr/lib/systemd/user/kd-server.service"
}
