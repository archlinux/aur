# Maintainer: lzsnyy <710080675@qq.com>

pkgname=trae-ide
pkgver=2.3.119966
pkgrel=1
pkgdesc="AI-powered IDE by ByteDance"
arch=('x86_64' 'aarch64')
url="https://www.trae.cn/"
license=('LicenseRef-Trae')
conflicts=('trae' 'trae-bin')
depends=('nss' 'alsa-lib' 'gtk3' 'at-spi2-core' 'libsecret' 'libxkbfile' 'zeromq')
optdepends=('libappindicator-gtk3: System tray support'
            'xdg-utils: Open URLs and files with default applications'
            'python: Python extension support'
            'nodejs: Node.js extension scripts')
options=('!strip' '!debug')
install=${pkgname}.install
source=(
  "trae.sh"
  "trae.desktop"
  'trae-16.png'
  'trae-22.png'
  'trae-24.png'
  'trae-32.png'
  'trae-48.png'
  'trae-64.png'
  'trae-128.png'
  'trae-256.png'
  'trae-512.png'
)
source_x86_64=("Trae-linux-x64-${pkgver}-${pkgrel}.tar.gz::https://lf-cdn.trae.com.cn/obj/trae-com-cn/pkg/app/releases/stable/${pkgver}/linux/TRAE-linux-x64.tar.gz")
source_aarch64=("Trae-linux-arm64-${pkgver}-${pkgrel}.tar.gz::https://lf-cdn.trae.com.cn/obj/trae-com-cn/pkg/app/releases/stable/${pkgver}/linux/TRAE-linux-arm64.tar.gz")
b2sums=(
  '893d21c29fb84a2b349084750b5499a2722c95ce64aba2ef7157c6a8364e5b6dcb6dca7249583c0d6a3fbde8492ac5fff2b937e77e3d53ba48e533e7d2e34ec9'
  '4f361b9a0735b952bc9800777b62e58cdd74c2bfb39c13d875ba5ec7ccd1045878423d822c58c01f23d60384b81a7575e32c71a11b98362e7a8cd96f855ca7cf'
  'c2d1082de7f6b5b2b46d65293d5d665cc0be65b71292c1dca8eb24c14070e3105b47ebf54630b8ae305ab33d3ddc01ba409bab7375775ebaaffb66e982db5afe'
  '7886b57bb69f94b65b3271c723ac974a28aef511b10837ede853e75832bcc3afcad225d42981dffbcabb5ead2d9387a77567451e5ec0988c29014db7c3c18998'
  'd7f2029b92124a5bcbe9f5fd4747ca6b92cb8b3618a1683ebf69b94d53c59236425107035b50db80414a01535aff2fdbe40239a8435fb43f8ea052815df72620'
  'a4cf5d8d2d480ed905925174e2da99e307a0fd5459f8f0f8adae582c51120c51b33c687937d5c6ddf53adbf28390cd7fd154247b7a7266bbb2e54275ea560ecf'
  'd693c088c5354fa321b743e04c540a777acb4838fff83bd32b66ab67e0611332dbf0e087b6b1ce2ac094f7e0ec55175ea4abbe77c90f832ef02a91ac9e679902'
  '1c2ce63dd8cee3dda4b89383ac15aec558cf20c9b489df175b9093b9856a71d097641ded17566b867c9ff2b6ae99e87dcb45ded407f27644ab6d5c41d7182a67'
  '4798e948cb50f8724efad52a55c47a9e3d9916465392390ffdc560a524283c1abeadcd6144a9c5428b386cd4ccc0c096d68f73ec1a4a0a9fdd11f2b0df8dd84a'
  'ad1107818da7549b1b0f02f6e721b4667235587ae811c751b2986e9d3b8d7fab03d2edc60ebc29874047241339ba4ac24df9c1796276be9cc3d63ca6586ae12f'
  'c026381b56a35705943a6d9992913ffbb3307614b6b7b2480fd5478c8de136cba49e0b1ef8726bf89b87f7db0660c23f76fdb0b5c6be9740d0bacc5f3ae07043'
)
b2sums_x86_64=('8852ee56bc396ce788155360ab921ce4e6ddc92ad580d4cc85e6cb00cbaac27772520a014f6f1f4027695de4c3ce7faa34caab5ebfcd31086299ebf347cd23c2')
b2sums_aarch64=('0e07c50de2e0d38d77a6e4919b39b942700f76f5b224621e96973d88a44cb83d98f8083b899e4470a55f000afaa0504fcbcc2744dad0e4784240494431b9cfa9')

package() {
    local f _size
    install -d "${pkgdir}/opt/trae"

    for f in "${srcdir}"/*; do
        case "${f##*/}" in
            trae.sh|trae.desktop|trae-[0-9]*.png|*.tar.*) continue ;;
        esac
        cp -a "$f" "${pkgdir}/opt/trae/"
    done

    # SUID sandbox
    chmod 4755 "${pkgdir}/opt/trae/chrome-sandbox"

    # Launcher
    install -Dm755 "${srcdir}/trae.sh" "${pkgdir}/usr/bin/trae"

    # Desktop entry
    install -Dm644 "${srcdir}/trae.desktop" "${pkgdir}/usr/share/applications/trae.desktop"

    # Install confirmed offline artwork without adding another badge.
    for _size in 16 22 24 32 48 64 128 256 512; do
      install -Dm644 "${srcdir}/trae-${_size}.png" \
        "${pkgdir}/usr/share/icons/hicolor/${_size}x${_size}/apps/trae.png"
    done

    # License
    install -Dm644 "${pkgdir}/opt/trae/resources/app/LICENSE.txt" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 "${pkgdir}/opt/trae/resources/app/ThirdPartyNotices.txt" "${pkgdir}/usr/share/licenses/${pkgname}/ThirdPartyNotices"
    install -Dm644 "${pkgdir}/opt/trae/LICENSES.chromium.html" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSES.chromium.html"

    # Shell completions
    install -Dm644 "${pkgdir}/opt/trae/resources/completions/bash/trae" "${pkgdir}/usr/share/bash-completion/completions/trae"
    install -Dm644 "${pkgdir}/opt/trae/resources/completions/zsh/_trae" "${pkgdir}/usr/share/zsh/site-functions/_trae"

    # Remove unnecessary files
    rm -rf "${pkgdir}/opt/trae/node_modules"
    find "${pkgdir}/opt/trae" -name "*.asc" -delete
    find "${pkgdir}/opt/trae" -name "*.bat" -delete
    find "${pkgdir}/opt/trae" -type d -name "rush-logs" -exec rm -rf {} +

    # Remove bundled GCC runtime libraries (conflict with system gcc-libs, breaks ckg indexing)
    rm -fv "${pkgdir}/opt/trae/resources/app/modules/ckg/binary/libstdc++.so.6"
    rm -fv "${pkgdir}/opt/trae/resources/app/modules/ckg/binary/libgcc_s.so.1"
}
