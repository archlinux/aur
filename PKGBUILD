# Maintainer: Guru <anjanaya@gmail.com>
pkgname=iosmux-bin
pkgver=0.17.1
pkgrel=1
pkgdesc="Linux-first Apple dev toolkit and MCP server for coding agents (x86sim, remote xcodebuild, USB devices, QA)"
arch=('x86_64' 'aarch64')
url="https://github.com/minpeter/iosmux"
license=('MIT')
depends=('gcc-libs' 'glibc')
optdepends=('openssh: remote Mac hosts and service tunnels'
            'rsync: remote xcodebuild source sync (iosmux dev)')
provides=('iosmux')
conflicts=('iosmux')
options=('!debug')
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::https://github.com/minpeter/iosmux/releases/download/v${pkgver}/iosmux-v${pkgver}-linux-x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::https://github.com/minpeter/iosmux/releases/download/v${pkgver}/iosmux-v${pkgver}-linux-arm64.tar.gz")
sha256sums_x86_64=('8e3f5b621c34a918dc602c781f57ea1519c9d0d7d6ea4562830acb89e1852187')
sha256sums_aarch64=('92c16889c093f8885c7b3f341aea2f2a50c37affa59af78e540cbd878236131e')

package() {
    local _uarch
    case "${CARCH}" in
        x86_64)  _uarch='x86_64' ;;
        aarch64) _uarch='arm64' ;;
    esac
    cd "${srcdir}/iosmux-v${pkgver}-linux-${_uarch}"
    install -Dm755 iosmux "${pkgdir}/usr/bin/iosmux"
    install -Dm644 -t "${pkgdir}/usr/share/doc/iosmux" README.md iosmux.example.toml
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
