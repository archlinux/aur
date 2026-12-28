# Maintainer: Kotz <kotz at getgoogleoff dot me>

pkgname='wormhole-net-bin'
pkgver='1.0.0.0'
pkgrel=1
pkgdesc='CLI tool for the Wormhole file sharing web application'
arch=('x86_64' 'aarch64')
url='https://github.com/Kaoticz/Wormhole.NET'
license=('Apache-2.0')
provides=('wormhole')
options=('!strip')
source_x86_64=("https://github.com/Kaoticz/Wormhole.NET/releases/download/${pkgver}/Wormhole.NET_linux-x64.zip")
source_aarch64=("https://github.com/Kaoticz/Wormhole.NET/releases/download/${pkgver}/Wormhole.NET_linux-arm64.zip")
sha256sums_x86_64=('4a346d0f9ad467794d143c38cb53eb2bf7b412e73e552c782ce608d9b0183589')
sha256sums_aarch64=('dccbeee486d374bed5de1e4bb98e77d91177273cf624ced2c1080352471c092b')

package()
{
    # Pick the correct architecture
    architecture=$([[ -d ${srcdir}/Wormhole.NET_linux-x64 ]] && echo 'x64' || echo 'arm64')

    # Install Wormhole
    install -Dm755 "${srcdir}/Wormhole.NET_linux-${architecture}/wormhole" "${pkgdir}/usr/bin/wormhole"

    # Clean up - Delete the zip file
    rm "$(readlink -f "${srcdir}/Wormhole.NET_linux-${architecture}.zip")"
}
