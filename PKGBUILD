# Maintainer: Kristofer Lund <kristoferlund@users.noreply.github.com>
pkgname=ostt-vulkan-bin
pkgver=0.0.38
pkgrel=1
pkgdesc="Open Speech-to-Text: terminal app for recording and transcribing audio (prebuilt binary, AMD/Intel Vulkan build)"
arch=('x86_64')
url="https://github.com/kristoferlund/ostt"
license=('MIT')
depends=('glibc' 'gcc-libs' 'openssl' 'alsa-lib' 'vulkan-icd-loader')
optdepends=(
    'vulkan-driver: GPU driver providing a Vulkan ICD (e.g. vulkan-radeon, vulkan-intel)'
    'wl-clipboard: clipboard support on Wayland'
    'xclip: clipboard support on X11'
    'mpv: better audio playback for `ostt replay`'
    'ffmpeg: audio formats OSTT does not read or write itself, such as AMR, WMA and MP3 recordings'
)
provides=("ostt=${pkgver}")
conflicts=('ostt')
options=('!debug')
source=("ostt-${pkgver}-vulkan.tar.gz::${url}/releases/download/v${pkgver}/ostt-${pkgver}-x86_64-unknown-linux-gnu-vulkan.tar.gz"
        'LICENSE'
        'ostt.bash'
        '_ostt'
        'ostt.fish')
sha256sums=('d639fae554bb503306ba1c7c0a36655928e416e2e9bf8ad0a1c8992044ed2e28'
            '8bcb6bd9c06c2cce21a54db8e1455c1aa154275667828f772dd74d03272e65bd'
            '0c9c236bfb238cda3883a6a3dd1e9b6cec8886856507348542ca79e22bf7a79a'
            'ed014d8a47ffb207bea22f9d17c60871ecdd33a74618d76a003d2c33d6bcb221'
            '1adb9bec10040e406cc877c0a8910af7aceabb193079c089c6a632d55d59d905')

package() {
    install -Dm755 ostt "${pkgdir}/usr/bin/ostt"
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"

    install -Dm644 ostt.bash "${pkgdir}/usr/share/bash-completion/completions/ostt"
    install -Dm644 _ostt "${pkgdir}/usr/share/zsh/site-functions/_ostt"
    install -Dm644 ostt.fish "${pkgdir}/usr/share/fish/vendor_completions.d/ostt.fish"
}
