# Maintainer: lzsnyy <710080675@qq.com>

pkgname=trae-cn-ide
pkgver=2.3.119685
pkgrel=1
pkgdesc="AI-powered IDE by ByteDance (Chinese Domestic Version)"
arch=('x86_64' 'aarch64')
url="https://www.trae.cn/"
license=('LicenseRef-Trae')
conflicts=('trae-cn' 'trae-cn-bin')
depends=('nss' 'alsa-lib' 'gtk3' 'at-spi2-core' 'libsecret' 'libxkbfile' 'zeromq')
optdepends=('libappindicator-gtk3: System tray support'
            'xdg-utils: Open URLs and files with default applications'
            'python: Python extension support'
            'nodejs: Node.js extension scripts')
options=('!strip' '!debug')
install=${pkgname}.install
source=(
  "trae-cn.sh"
  "trae-cn.desktop"
  'trae-cn-16.png'
  'trae-cn-22.png'
  'trae-cn-24.png'
  'trae-cn-32.png'
  'trae-cn-48.png'
  'trae-cn-64.png'
  'trae-cn-128.png'
  'trae-cn-256.png'
  'trae-cn-512.png'
)
source_x86_64=("Trae_CN-linux-x64-${pkgver}-${pkgrel}.tar.gz::https://lf-cdn.trae.com.cn/obj/trae-com-cn/pkg/app/releases/stable/${pkgver}/linux/TRAE_CN-linux-x64.tar.gz")
source_aarch64=("Trae_CN-linux-arm64-${pkgver}-${pkgrel}.tar.gz::https://lf-cdn.trae.com.cn/obj/trae-com-cn/pkg/app/releases/stable/${pkgver}/linux/TRAE_CN-linux-arm64.tar.gz")
b2sums=(
  'b16bf7b4e9a60d3f2d04fda6b7c6f2ca224009daffeae4e2b82a2b0f2f95d8821ebb45a6a2c394357b6a55b25c801181a3200f25a373202adb0c2637b7b9d5b0'
  '9e0d6934891325eeea1e83c4d79db3f80cc91a2507302601c10763f08cfd55dfbcb456d3b64540e44229b821786d445cfc2d7a5424446c2a233a742c69e55450'
  '48bf253825def47676ae4fff6d6a642ccd43d9d09aba61adc921671c6751b7432f73faa2c401ef705821556d2f4e720ceb50b441fbf01979c21d52d7ddb3cf07'
  'f9181a76bf8fdb78c62b1f04a412828828c57d006991b2c25182de67e9fbbb052c1257325a366f120f4bbb978750d752cb35b460c33168d55c873d37ad37c28e'
  'd76198fd0f43a9bfa746780885d3c31cb8322e0bee3b15d6d9e75ccba8d099c1767e90fdc8a7f6de3aa10e136f623a4319c95e199038e51ccea6c3f6305f1e89'
  'a8fa7b75fee4c79e2dfb7a746edf53785e7225a2d054c2a59a492e149d9f7f572d2b378d48a939bd53e8bdb60b2af5398e366253a29b6919658bd0a43f916c0b'
  '5b7ab51fe4a47c7c4a305d0f8439f68e8db0e628ab897f87bb0b9b49509d37905e2dac33f7fff3e649f117bfeba5bc8a0c18e8354575bf38de48daf263d3d0d8'
  'ee6a6e28a8f3b0d1f4a6b2f265a5e497f8705f17e2f89b7752d41e063bb949e2c720b4c2dd8c340bc77fe6d7ff69d3e0640690816576f0f8d12ffb9e67fc6127'
  '76f6c7314b54df40d7677113f44f4fc68d3037b50d43bedfa2b99d56d5729abdf3203b1b157e31608d41aa186e6aeadaa73584c15272da84e217af529414f0cb'
  'ca29c96db36b0a49dd29fb935ec277da4953e049fd654fd02b657f87e6f895475943812b97c8b1db78f1dd1566d0dd74a27f52bb65a39f00b40197ec8b80a5b5'
  'e525aa5b5ea1e517be23444879caa2acb93cb00451c5876b6c5b612975fe748733a62266a6fcd5fba8a2c0ee073496b398dc17aeaa9b51ff6cca737cb9ab09f0'
)
b2sums_x86_64=('f034da7b077e332afaaea534918b5dcf8bb443e0a4b4d1a9fd234c112229a5fa1b0e1ef205e482b4944578c89e4d83c953f77a84d86688e8124a01cef023512e')
b2sums_aarch64=('456583669e659af9dd7447c66392f5c9d62c33e91dbc3fb03beeb1b914e2f6b9f133c3ba444eab8ea0928116f40fbd682ee1d2689f6a64d60c4be898c8a2c037')

package() {
    local f _size
    install -d "${pkgdir}/opt/trae-cn"

    for f in "${srcdir}"/*; do
        case "${f##*/}" in
            trae-cn.sh|trae-cn.desktop|trae-cn-[0-9]*.png|*.tar.*) continue ;;
        esac
        cp -a "$f" "${pkgdir}/opt/trae-cn/"
    done

    # SUID sandbox
    chmod 4755 "${pkgdir}/opt/trae-cn/chrome-sandbox"

    # Launcher
    install -Dm755 "${srcdir}/trae-cn.sh" "${pkgdir}/usr/bin/trae-cn"

    # Desktop entry
    install -Dm644 "${srcdir}/trae-cn.desktop" "${pkgdir}/usr/share/applications/trae-cn.desktop"

    # Install confirmed offline artwork without adding another badge.
    for _size in 16 22 24 32 48 64 128 256 512; do
      install -Dm644 "${srcdir}/trae-cn-${_size}.png" \
        "${pkgdir}/usr/share/icons/hicolor/${_size}x${_size}/apps/trae-cn.png"
    done

    # License
    install -Dm644 "${pkgdir}/opt/trae-cn/resources/app/LICENSE.txt" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 "${pkgdir}/opt/trae-cn/resources/app/ThirdPartyNotices.txt" "${pkgdir}/usr/share/licenses/${pkgname}/ThirdPartyNotices"
    install -Dm644 "${pkgdir}/opt/trae-cn/LICENSES.chromium.html" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSES.chromium.html"

    # Shell completions
    install -Dm644 "${pkgdir}/opt/trae-cn/resources/completions/bash/trae-cn" "${pkgdir}/usr/share/bash-completion/completions/trae-cn"
    install -Dm644 "${pkgdir}/opt/trae-cn/resources/completions/zsh/_trae-cn" "${pkgdir}/usr/share/zsh/site-functions/_trae-cn"

    # Remove unnecessary files
    rm -rf "${pkgdir}/opt/trae-cn/node_modules"
    find "${pkgdir}/opt/trae-cn" -name "*.asc" -delete
    find "${pkgdir}/opt/trae-cn" -name "*.bat" -delete
    find "${pkgdir}/opt/trae-cn" -type d -name "rush-logs" -exec rm -rf {} +

    # Remove bundled GCC runtime libraries (conflict with system gcc-libs, breaks ckg indexing)
    rm -fv "${pkgdir}/opt/trae-cn/resources/app/modules/ckg/binary/libstdc++.so.6"
    rm -fv "${pkgdir}/opt/trae-cn/resources/app/modules/ckg/binary/libgcc_s.so.1"
}
