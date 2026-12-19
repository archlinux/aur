# Maintainer: logan_reed <liulingzhang.work@icloud.com>

pkgname=wowtype-pre-bin
pkgver=0.7.19
pkgrel=1
pkgdesc="WeChat-style pinyin input method for fcitx5 (pre-release)"
arch=('x86_64' 'aarch64')
url="https://github.com/Gloridust/WowType"
license=('MIT' 'Apache-2.0' 'GPL-3.0-only' 'LGPL-3.0-only' 'CC-BY-SA-4.0' 'LicenseRef-CC-BY-2.0-FR' 'Unicode-3.0')
# libwowtype.so 的 NEEDED 含 libFcitx5* / libasound.so.2 / libstdc++.so.6 / libgcc_s.so.1 / libc.so.6；
# wowtype-config 为 Python 脚本
depends=('alsa-lib' 'fcitx5' 'gcc-libs' 'glibc' 'python')
optdepends=(
    'python-gobject: Settings GUI (wowtype-config)'
    'gtk4: Settings GUI'
    'libadwaita: Settings GUI'
    'fcitx5-gtk: GTK application input support'
    'fcitx5-qt: Qt application input support'
    'fcitx5-configtool: Graphical input method configuration'
    'noto-fonts-emoji: Color emoji in candidate window'
    'curl: Translation mode and offline voice model download'
    'unzip: Offline voice model extraction'
    'gnome-shell: Optional GNOME Shell theme and voice bar extension'
)
provides=("wowtype=${pkgver}")
conflicts=('wowtype')
options=('!strip' '!debug')
install=wowtype-pre-bin.install

# 采用上游 ubuntu24.04 deb：同时提供 amd64/arm64，且对 glibc/fcitx5 版本要求适中。
# URL 保持字面量供 updater 改写，且不在 source_<arch> 中使用 ${CARCH}。
source_x86_64=(
    "https://github.com/Gloridust/WowType/releases/download/v0.7.19/wowtype_0.7.19_ubuntu24.04_amd64.deb"
)
source_aarch64=(
    "https://github.com/Gloridust/WowType/releases/download/v0.7.19/wowtype_0.7.19_ubuntu24.04_arm64.deb"
)
b2sums_x86_64=(
    'a8718950bb0ef76e154921239b298c42854db3de011db2861a355132545a9bcdc70fdd5b63a94d49f4b13f3d2ebe733b6391b1ccb314981ca7db68e22c063d0c'
)
b2sums_aarch64=(
    '1fd13fa31c8bae62c29418c30adf23fc902717e6448335d03e3cf03ce80a11cc39cf8d59eeea03a7750bab7efae3bb16b629f959031c4a529f935404ced7fb37'
)

package() {
    local _multiarch
    case "${CARCH}" in
        x86_64)  _multiarch="x86_64-linux-gnu" ;;
        aarch64) _multiarch="aarch64-linux-gnu" ;;
        *)
            echo "Unsupported architecture: ${CARCH}" >&2
            return 1
            ;;
    esac

    local _stage="${srcdir}/deb-root"
    rm -rf "${_stage}"
    mkdir -p "${_stage}"

    # makepkg 已将 deb 外层 ar 归档解压到 ${srcdir}，此处直接解开 data.tar.*
    bsdtar --no-same-owner -xf "${srcdir}"/data.tar.* -C "${_stage}"

    # 安装除 Debian multiarch lib 与 doc 外的全部内容
    cp -a "${_stage}/usr" "${pkgdir}/"
    rm -rf "${pkgdir}/usr/lib/${_multiarch}" "${pkgdir}/usr/share/doc"
    rmdir "${pkgdir}/usr/lib" 2>/dev/null || true

    # 将 Debian multiarch 插件路径映射到 Arch 的 /usr/lib/fcitx5/
    install -Dm755 "${_stage}/usr/lib/${_multiarch}/fcitx5/libwowtype.so" \
        "${pkgdir}/usr/lib/fcitx5/libwowtype.so"

    # 安装许可证及数据源声明
    install -Dm644 "${_stage}/usr/share/doc/wowtype/copyright" \
        "${pkgdir}/usr/share/licenses/${pkgname}/copyright"
    install -Dm644 "${_stage}/usr/share/doc/wowtype/DATA-SOURCE.txt" \
        "${pkgdir}/usr/share/licenses/${pkgname}/DATA-SOURCE.txt"
    install -Dm644 "${_stage}/usr/share/doc/wowtype/WUBI-SOURCE.txt" \
        "${pkgdir}/usr/share/licenses/${pkgname}/WUBI-SOURCE.txt"
    install -Dm644 "${_stage}/usr/share/doc/wowtype/WUBI-AUTHORS" \
        "${pkgdir}/usr/share/licenses/${pkgname}/WUBI-AUTHORS"
}
