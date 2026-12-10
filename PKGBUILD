# Maintainer: ray-powered <xinyuwei1024@gmail.com>

_pkgname=ur22c-control
pkgname="${_pkgname}-git"
pkgver=0.2.0.r0.g6e56760
pkgrel=1
pkgdesc="Terminal mixer and DSP effect editor for the Steinberg UR22C (git version)"
arch=('any')
url="https://github.com/ray-powered/ur22c-control"
license=('GPL-3.0-or-later AND MIT')
depends=('python' 'python-rtmidi')
makedepends=('git')
optdepends=(
    'ur22c-ucm: ALSA UCM2 multi-bus profiles for USB Configuration 2'
    'ur22c-dkms: patched snd-usb-audio kernel module for USB Configuration 2'
    'sudo: switch USB Configuration 1/2 from urmixer settings'
)
provides=("${_pkgname}")
conflicts=("${_pkgname}")
install="${_pkgname}.install"
source=(
    "${_pkgname}::git+${url}.git"
    "${_pkgname}.install"
    "urmixer.desktop"
    "urfx.desktop"
)
sha256sums=('SKIP'
            'bbf52ac1ff44db81fc24f6e6f52786c68e53487509efcfd547d2e34da7ffd0e5'
            '8b094fc370198083a51d26df777ed43f94fec348f636d9e93925ea3ab4c909dd'
            '1297a17967839ce6a4c5b070032ef40be58a5a5fa57a4bc6e60c354da7e766e8')

pkgver() {
    cd "${srcdir}/${_pkgname}"
    git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

package() {
    cd "${srcdir}/${_pkgname}"

    local appdir="${pkgdir}/usr/share/${_pkgname}"
    install -d "$appdir" "${pkgdir}/usr/bin"

    install -Dm755 urmixer.py urfx.py urproto.py -t "$appdir"
    install -Dm644 urbulk.py urengine.py urpanel.py -t "$appdir"
    install -Dm644 data/ur22c_params.json data/ur22c_manifest.json -t "${appdir}/data"

    install -Dm755 udev/vendor-config.sh -t "${appdir}/udev"
    install -Dm644 udev/README.md -t "${appdir}/udev"
    install -Dm644 udev/99-ur22c.rules "${pkgdir}/usr/lib/udev/rules.d/99-ur22c.rules"

    python -m compileall -q -f -d "/usr/share/${_pkgname}" "$appdir"

    local cmd
    for cmd in urmixer urfx urproto; do
        printf '#!/bin/sh\nexec python3 /usr/share/%s/%s.py "$@"\n' "$_pkgname" "$cmd" \
            > "${pkgdir}/usr/bin/${cmd}"
        chmod 755 "${pkgdir}/usr/bin/${cmd}"
    done

    install -Dm644 "${srcdir}/urmixer.desktop" "${pkgdir}/usr/share/applications/urmixer.desktop"
    install -Dm644 "${srcdir}/urfx.desktop" "${pkgdir}/usr/share/applications/urfx.desktop"

    install -Dm644 README.md "${pkgdir}/usr/share/doc/${_pkgname}/README.md"
    install -Dm644 udev/README.md "${pkgdir}/usr/share/doc/${_pkgname}/udev-README.md"

    install -Dm644 LICENSE.urcontrol "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.urcontrol"
}
