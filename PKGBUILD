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
  'b382ffa5dfdb9544560f5286ba8f5fe0507b8c619bdb014ecf390f3c4de26ead0df7c74bd9dad67c483769b3f5990489b38fa1698131a4945460508469c9810a'
  '92bd02f167616adce26cf0abb9a3ea696fefc314bb6848cdb7f4c188dd4ff9bb9d060c61020f3fe196fc1d3d63230726730be655a92e708ef36872b000863ac3'
  '1f354803ed2b94b4da2833f9d7177b2300544ef54f9b412d783cf966b7cb05bb0de7dbaafc1403f1c6e31e93935603746d447ff470854d340fdda695069e1d84'
  'bc608f70035a42b4b683aaaf9118da59e16396a52df20fdee6247531afd208d257f7dec998ce390ed090a68916deacd1aebd8b5895790a56aaf39f7135689db8'
  '4c9380207416650e4317ce166bcab0888e4cd0469c5059292b352122f13d56c6b5d729a2fdc22b2bfe8f883b479b084ac76e52644bc37738a9d9ef40d6647b07'
  'fda2a8de314e39e98276d1f27a8409beb2c60ce048f977357f3567f4746798c52158ca2ae04b3939b4e8df27b9e6dab6524e40c8ca9dec418b83eb8fb857ad5f'
  'cb3bde9fc02f599b093b2eef7ec2c9344c2fe8c6348ad14b3eb851659e299143564e35bfc433e7145b73646a9d4038337e29a0201c5252a7ec1f125f575d6a1c'
  '0e0f2286525641d967f065f221bbbef23638169a11a8042650059b7dae8d2c2ee835f91b4ee9df46f33ef9103f6a6abbbfa844b4c34b8b78ec629ed8c2d899d4'
  'b14c5633c9032c3d05d76884bb5a592315e45e03aa0310c24ef789a8dbd54aceadc335f7de504060cd7389e4df67b215d7a5dfa2a7319e67ceba4634f81aef1f'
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
