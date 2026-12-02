# Maintainer: Kristofer Lund <kristoferlund@users.noreply.github.com>
pkgname=ostt-vulkan-bin
pkgver=0.0.37
pkgrel=1
pkgdesc="Open Speech-to-Text: terminal app for recording and transcribing audio (prebuilt binary, AMD/Intel Vulkan build)"
arch=('x86_64')
url="https://github.com/kristoferlund/ostt"
license=('MIT')
depends=('glibc' 'gcc-libs' 'openssl' 'alsa-lib' 'ffmpeg' 'vulkan-icd-loader')
optdepends=(
    'vulkan-driver: GPU driver providing a Vulkan ICD (e.g. vulkan-radeon, vulkan-intel)'
    'wl-clipboard: clipboard support on Wayland'
    'xclip: clipboard support on X11'
    'mpv: better audio playback for `ostt replay`'
)
provides=("ostt=${pkgver}")
conflicts=('ostt')
options=('!debug')
source=("ostt-${pkgver}-vulkan.tar.gz::${url}/releases/download/v${pkgver}/ostt-${pkgver}-x86_64-unknown-linux-gnu-vulkan.tar.gz"
        'LICENSE'
        'ostt.bash'
        '_ostt'
        'ostt.fish')
sha256sums=('6fc43dbdb5d9bbe99e5bffdc9a363452d5472a8b4450392652d02219ef3d86ac'
            '8bcb6bd9c06c2cce21a54db8e1455c1aa154275667828f772dd74d03272e65bd'
            '8ef4733fbdeff4dfbcb176ee5b2975beb054916447e598b2d19ae2e04f37cc14'
            'c7c9c737c3b74b260b7e90b83a2bba0c4439fb2b8220069dcd23513bb06eab95'
            '43c18893d7913b08c78eda92aeff17835426e39bcc6f908d8def49991ca1b606')

package() {
    install -Dm755 ostt "${pkgdir}/usr/bin/ostt"
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"

    install -Dm644 ostt.bash "${pkgdir}/usr/share/bash-completion/completions/ostt"
    install -Dm644 _ostt "${pkgdir}/usr/share/zsh/site-functions/_ostt"
    install -Dm644 ostt.fish "${pkgdir}/usr/share/fish/vendor_completions.d/ostt.fish"
}
