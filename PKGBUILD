# Maintainer: Yakov Till <yakov.till@gmail.com>
pkgname=sunrise-bin
pkgver=1.3.11
pkgrel=1
pkgdesc='Minecraft Java Edition client and launcher rewritten in Rust'
arch=('x86_64')
url='https://playsunrise.net/'
license=('LicenseRef-PolyForm-Shield-1.0.0' 'LicenseRef-Sunrise-Additional-Terms-1.0')
# Do not provide or conflict with `sunrise`: that AUR base is an unrelated D-Bus service.
depends=('glibc' 'libgcc' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11' 'hicolor-icon-theme')
optdepends=('wayland: Wayland windowing'
            'vulkan-icd-loader: Vulkan rendering'
            'libglvnd: OpenGL and EGL rendering'
            'vulkan-driver: Vulkan graphics driver'
            'xdg-utils: open links from the launcher'
            'gcc: native mod builds'
            'pkgconf: native mod builds'
            'alsa-lib: native mod builds'
            'systemd-libs: native mod builds using libudev')
options=('!strip' '!debug')
source=("sunrise-launcher-${pkgver}-linux-x86_64.tar.gz::https://github.com/sunrise-org/sunrise/releases/download/launcher@${pkgver}/sunrise-launcher-linux-x86_64.tar.gz"
        "sunrise-${pkgver}.svg::https://raw.githubusercontent.com/sunrise-org/sunrise/launcher@${pkgver}/packaging/icons/hicolor/scalable/apps/sunrise.svg"
        'sunrise-launcher.desktop')
sha256sums=('2e224ad6d0b548068b9188c48ca77d8ecc362e025c8669e70bd2c3056ef56e16'
            'd791ddcfe2cf077865bd6d50e44db9921a89fe836237b3d6f0d76f83feda71bb'
            'feda817746110c8e4a04aeb018f2ee2a698d3e9f7189cec12d8e318860db2e85')

latestver() {
    gh api --paginate repos/sunrise-org/sunrise/tags --jq '.[].name' |
        sed -nE 's/^launcher@([0-9]+(\.[0-9]+)*)$/\1/p' | sort -V | tail -1
}

package() {
    install -Dm755 sunrise-launcher "${pkgdir}/usr/bin/sunrise-launcher"
    install -Dm644 sunrise-launcher.desktop "${pkgdir}/usr/share/applications/sunrise-launcher.desktop"
    install -Dm644 "sunrise-${pkgver}.svg" "${pkgdir}/usr/share/icons/hicolor/scalable/apps/sunrise.svg"

    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/$pkgname/LICENSE"
    for _license in LICENSES/*; do
        install -Dm644 "$_license" "${pkgdir}/usr/share/licenses/$pkgname/$_license"
    done
}
