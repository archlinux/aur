# Maintainer: Chapman <touch65536@gmail.com>

pkgname=tencent-qq
_base_pkgver=3.2.36-55723
pkgver=3.2.36_55723
pkgrel=1
pkgdesc="Tencent QQ for Linux with native Wayland auto-detection and secure Bubblewrap sandbox"
arch=('x86_64' 'aarch64' 'loong64')
url="https://im.qq.com/linuxqq/"
license=('LicenseRef-Proprietary')
provides=('qq' 'linuxqq' 'tencent-qq-bin')
conflicts=('qq' 'linuxqq' 'linuxqq-nt-bwrap' 'tencent-qq-bin')
depends=(
    'alsa-lib'
    'at-spi2-core'
    'bubblewrap'
    'gjs'
    'gtk3'
    'libnotify'
    'nss'
)
optdepends=(
    'libappindicator-gtk3: System tray icon support'
    'xdg-desktop-portal: Desktop portal integration for opening links/files in host apps and file dialogs'
)
options=(!strip !debug)

source=(
    "qq.sh"
    "qq-dladdr-fix.c"
    "qq.desktop"
    "LICENSE"
)

_url_prefix="https://qqdl.gtimg.cn/qqfile/QQNT/9.9.38/beta/1f13231a"
source_x86_64=("${pkgname}-${pkgver}-amd64.deb::${_url_prefix}/linuxqq_${_base_pkgver}_amd64.deb")
source_aarch64=("${pkgname}-${pkgver}-arm64.deb::${_url_prefix}/linuxqq_${_base_pkgver}_arm64.deb")
source_loong64=("${pkgname}-${pkgver}-loongarch64.deb::${_url_prefix}/linuxqq_${_base_pkgver}_loongarch64.deb")

noextract=("${pkgname}-${pkgver}-"{amd64,arm64,loongarch64}.deb)

sha256sums=(
    'bc7588520867fd808785ac538a17b370b8e779df8ac391b009ab88b5c2d2dbbd'
    'e60371c9f3efcada19342489fc11d2298b6f160847e6c1ce9b20cd6b6fd4fbe2'
    'a06f6e4f1674de4bc4895d8e499d83814b2fefea88b3c1cbf49621c137495ba9'
    '74ebe2e5775c75d1e62a76ea0304bc77851ee5db92e539b94af264d25ac184dc'
)

sha256sums_x86_64=(
    '68da7d61a0798f79e65788fb8c07497e1800954c3b7110e510a576d21312f48c'
)
sha256sums_aarch64=(
    'd523b00a52fb8cc81cf40700943fa51dd57b925c2210fda80de5ebdfa364d167'
)
sha256sums_loong64=(
    'e32d16be1a17d99b965253818d0be8958cf8449bd2698464ef447117674cc139'
)

prepare() {
    local _deb_arch
    case "${CARCH}" in
        x86_64) _deb_arch="amd64" ;;
        aarch64) _deb_arch="arm64" ;;
        loong64) _deb_arch="loongarch64" ;;
    esac

    rm -f data.tar.*
    bsdtar -xf "${pkgname}-${pkgver}-${_deb_arch}.deb" 'data.tar.*'
}

build() {
    cc -shared -fPIC -O2 -Wall -Wextra ${CFLAGS} \
        -o "${srcdir}/libqq-dladdr-fix.so" "${srcdir}/qq-dladdr-fix.c" \
        ${LDFLAGS} -ldl -lpthread
}

package() {
    # Extract data from deb
    bsdtar -xf data.tar.* -C "${pkgdir}"

    # Install dladdr shim (workaround for upstream 256-byte argv[0] overflow)
    install -Dm755 "${srcdir}/libqq-dladdr-fix.so" "${pkgdir}/usr/lib/${pkgname}/libqq-dladdr-fix.so"

    # Install custom native Wayland + privacy sandbox launcher
    install -Dm755 "${srcdir}/qq.sh" "${pkgdir}/usr/bin/qq"
    ln -sf qq "${pkgdir}/usr/bin/${pkgname}"
    ln -sf qq "${pkgdir}/usr/bin/linuxqq"

    # Install clean desktop entry
    install -Dm644 "${srcdir}/qq.desktop" "${pkgdir}/usr/share/applications/qq.desktop"

    # Remove known vulnerable bundled libssh2
    rm -f "${pkgdir}/opt/QQ/resources/app"/libssh2.so.1 \
          "${pkgdir}/opt/QQ/resources/app/avsdk/bugly"/libssh2.so.1 2>/dev/null || true

    # Install license
    install -Dm644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
