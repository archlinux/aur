# Maintainer: crux <crrvx@outlook.com>

pkgname=piik-app-bin
_pkgname=piik-app
pkgver=3.2.0
pkgrel=1
pkgdesc="a free, open-source screen sharing tool"
arch=('x86_64' 'aarch64')
url="https://piik.tv"
license=('MIT')
depends=('glib2' 'gstreamer' 'gst-plugins-base-libs')
optdepends=(
    'gst-plugins-good: PulseAudio audio capture (pulsesrc)'
    'gst-plugins-ugly: H.264 encoding via x264enc'
    'gst-plugin-pipewire: PipeWire screen/audio capture (pipewiresrc)'
    'xdg-desktop-portal: screen capture through the desktop portal (Wayland)'
)
provides=("${_pkgname}")
conflicts=("${_pkgname}" "${_pkgname}-git")

source_x86_64=("${_pkgname}-${pkgver}-x64.zip::https://github.com/TNTcraftHIM/Piik/releases/download/v${pkgver}/${_pkgname}-linux-amd64.zip")
source_aarch64=("${_pkgname}-${pkgver}-aarch64.zip::https://github.com/TNTcraftHIM/Piik/releases/download/v${pkgver}/${_pkgname}-linux-arm64.zip")
sha256sums_x86_64=('401fb71e5ce87844812e54691f08d54518b05808c2b224753b1d49c8b3c0659e')
sha256sums_aarch64=('0a44ebac419892697f2d54847a516b39ad9d958f1a37a25605753b7f1095b0f3')

package() {
    # 主程序与运行时资源（保持上游目录结构）
    install -d "${pkgdir}/opt/${_pkgname}"
    cp -a --no-preserve=ownership \
        "${srcdir}/${_pkgname}" \
        "${srcdir}/runtime" \
        "${srcdir}/web" \
        "${pkgdir}/opt/${_pkgname}/"

    # /usr/bin 入口
    # 程序按 /proc/self/exe 回 /opt 找资源
    install -d "${pkgdir}/usr/bin"
    ln -s \
        "/opt/${_pkgname}/${_pkgname}" \
        "${pkgdir}/usr/bin/${_pkgname}"

    # 桌面文件与图标
    install -Dm644 \
        "${srcdir}/share/applications/${_pkgname}.desktop" \
        "${pkgdir}/usr/share/applications/${_pkgname}.desktop"
    install -Dm644 \
        "${srcdir}/share/icons/hicolor/256x256/apps/${_pkgname}.png" \
        "${pkgdir}/usr/share/icons/hicolor/256x256/apps/${_pkgname}.png"

    # 许可证与第三方声明
    install -Dm644 \
        "${srcdir}/LICENSE" \
        "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 \
        "${srcdir}/THIRD-PARTY-NOTICES.txt" \
        "${pkgdir}/usr/share/licenses/${pkgname}/THIRD-PARTY-NOTICES.txt"
}
