# Maintainer: Jose Cardoso <archlinux.org@josecardoso.com>
pkgname=opennow-bin
pkgver=1.0.8
pkgrel=1
pkgdesc="An open-source desktop client for GeForce NOW."
arch=('aarch64' 'x86_64')
url="https://github.com/OpenCloudGaming/OpenNOW"
license=('MIT')
depends=('alsa-lib' 'cef' 'fontconfig' 'freetype2' 'gcc-libs' 'libdrm' 'libgl' 'libglvnd' 'libva' 'libx11' 'libxcb' 'polkit' 'smolvm' 'wayland' 'zlib')
options=('!emptydirs' '!strip')
source_aarch64=("https://github.com/OpenCloudGaming/OpenNOW/releases/download/v${pkgver}/OpenNOW-Qt-${pkgver}-Linux-arm64.deb")
source_x86_64=("https://github.com/OpenCloudGaming/OpenNOW/releases/download/v${pkgver}/OpenNOW-Qt-${pkgver}-Linux-x64.deb")
sha256sums_aarch64=('c5603e7c5dd4486233761f187af3193f3e052cb3f0edfbd791f982a620c86a5b')
sha256sums_x86_64=('ca8c2f1cf90a8afb62adba905e26118a776900d5009943a9bf39d02732a99d05')

package(){
	tar -xz -f data.tar.gz -C "${pkgdir}"
	install -D -m644 "${pkgdir}/usr/share/doc/opennow/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
