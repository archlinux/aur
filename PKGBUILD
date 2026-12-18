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
  'd4bb3455ba3b3567004c99de870ecec757c622be676f5fee6e438f9a0ccaca2b3403ed9dfc75cf4228d2844b1208d5084afeb75fd042fbf62297273ec3108ec2'
  'c750fd7007613b95b9e2f02464d3f720e50af65e35e35a4d43c893b3f056621d3a49622985b4862c945013598cf83ace5e0a45f9294b2824c0bcdda639f69ddc'
  'f22e166b668f4b03e370d787a93e0893812ad939aa4dc9de2608cdafeb715c347f46d6b2caf97305cf336d6478583bc8457d583c272dca57eab9ba0721c8de32'
  '4d8bb06e0c01aa15e0610d6511d107d5010277826e1cd8044292ebdb1df237e1b03bea857ba9f846fa8f8097e41c38e5e0df56568c5c5e7a66413d10a13294f1'
  'b77ebbfadb2f8443c238b6d532c675204ac220b7ce8112b52aa837ddcf1171dbd4e7e24a170dcc65eeeeee9fa5bc91b3d0dbc2d658a21576e523e4f23405cb69'
  'a1341f02438c81b2ff2d7d877b25693435379126cc606fc52edb135e6e9c8e464743c4ef976589746f60195669783c16b1adfecf9c9d2c20981eade4296c5090'
  '1cd3630654613f2e3897853c605aa22d5e7444b74a4f4eaa298bcfa11d12695646b213fc0b7dcb5ac9d7e80cf1191e2ca9bcf2ed01a39852b0ca0a688028d873'
  '3382ddc808babfa49eff9ba4833073c8bd6bf5d5d388b7a3df4c878cbef558543d4f7e04896b7117ec3ac5f54bc9caf865205f4f3553c4caaf82549b47a054c6'
  '118fce82292c43b8efe99ff4004dff231fa8f7a69cf5399b45f65bcae6eb0cda7e7a6c0c152180dcc232b525cc5dd7ff8b76afe56ab278d999d8d6ba92cf2755'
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
