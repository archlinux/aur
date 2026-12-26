# Maintainer: Lejun Min <code at lejun dot site>

pkgname='plugdata-bin'
_name='plugdata'
pkgdesc='Plugin wrapper around Pure Data with a new JUCE GUI, allowing patching in DAWs'
pkgver=0.9.4
pkgrel=2
groups=('lv2-plugins' 'vst3-plugins' 'clap-plugins' 'pro-audio')
depends=('freetype2' 'libx11' 'libxrandr' 'libxext' 'libxinerama' 'libxrender' 'libxcursor' 'alsa-lib' 'curl')
makedepends=()
optdepends=()
provides=($_name)
conflicts=($_name)
arch=('x86_64' 'aarch64')
url='https://github.com/plugdata-team/plugdata'
license=('GPL3')
source=("${_name}.desktop" "${_name}.png")
source_x86_64=("$_name-$pkgver-x86_64.tar.xz::https://github.com/plugdata-team/plugdata/releases/download/v${pkgver/_/-}/plugdata-Arch-x64.tar.xz")
source_aarch64=("$_name-$pkgver-aarch64.tar.xz::https://github.com/plugdata-team/plugdata/releases/download/v${pkgver/_/-}/plugdata-Arch-aarch64.tar.xz")
sha256sums=('22cdffc139b070f9c1ada241068eef8d88c5b25fc16c4a2cd67582660c98e922'
    '6e583e7cf952a3b5a587ff85567406c9f3cb0d3516494368b89bc7af6871f869')
sha256sums_x86_64=('5619cb8e568b01512a8d0cb7b59c47c655b6f86c68736b47aef523eebf265784')
sha256sums_aarch64=('bef5d7d580d2c0805ad67873a2d84f5e93f5519602a93cac3774086b3e51a652')

package() {
    # Desktop entry & pixmaps
    install -Dm644 "${_name}.desktop" "${pkgdir}/usr/share/applications/${_name}.desktop"
    install -Dm644 "${_name}.png" "${pkgdir}/usr/share/pixmaps/${_name}.png"

    cd "${srcdir}/${_name}"

    # Every binary looks for plugdata-resources.bin in its own directory.
    # Upstream ships one copy plus hardlinks; install a single canonical copy
    # next to the standalone and symlink every plugin bundle to it.
    local _res="${pkgdir}/usr/lib/${_name}/${_name}-resources.bin"
    install -Dm644 "Standalone/${_name}-resources.bin" "${_res}"
    install -Dm755 "Standalone/${_name}" "${pkgdir}/usr/lib/${_name}/${_name}"

    # The standalone derives its directory from argv[0], so a bare `plugdata`
    # found via PATH would look in $PWD. Exec it with an absolute path.
    install -Dm755 /dev/stdin "${pkgdir}/usr/bin/${_name}" <<EOF
#!/bin/sh
exec /usr/lib/${_name}/${_name} "\$@"
EOF

    install -d "${pkgdir}"/usr/lib/{lv2,vst3,clap}
    cp -a LV2/*.lv2 "${pkgdir}/usr/lib/lv2/"
    cp -a VST3/*.vst3 "${pkgdir}/usr/lib/vst3/"
    install -m755 CLAP/*.clap "${pkgdir}/usr/lib/clap/"
    touch "${pkgdir}/usr/lib/clap/${_name}-resources.bin"

    find "${pkgdir}"/usr/lib/{lv2,vst3,clap} -name "${_name}-resources.bin" \
        -exec ln -srf "${_res}" {} \;
}
