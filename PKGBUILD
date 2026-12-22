# Maintainer: Glucy2 <glucy-2@outlook.com>

_pkgname=whatcable-plasmoid
_plasmoid_id=org.whatcable.plasmoid
pkgname=${_pkgname}-git
pkgver=r1.g53e9ef7
pkgrel=1
pkgdesc="KDE Plasma 6 widget to inspect USB speeds, USB-C cables, and USB-PD charging"
arch=('any')
url="https://github.com/Glucy-2/${_pkgname}"
license=('GPL-2.0-or-later')
depends=(
    'kirigami'
    'kirigami-addons'
    'libplasma'
    'plasma5support'
    'python'
    'qt6-declarative'
    'systemd'
    'whatcable-linux-cli'
)
makedepends=('git')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
source=("git+${url}.git")
sha256sums=('SKIP')

pkgver() {
    cd "${_pkgname}"
    if git describe --long --tags --abbrev=7 >/dev/null 2>&1; then
        git describe --long --tags --abbrev=7 |
            sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
    else
        printf 'r%s.g%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
    fi
}

check() {
    cd "${_pkgname}"
    ./scripts/test.sh
}

package() {
    cd "${_pkgname}"

    local _dest="${pkgdir}/usr/share/plasma/plasmoids/${_plasmoid_id}"
    install -Dm644 metadata.json "${_dest}/metadata.json"

    local _file
    while IFS= read -r -d '' _file; do
        if [[ -x "${_file}" ]]; then
            install -Dm755 "${_file}" "${_dest}/${_file}"
        else
            install -Dm644 "${_file}" "${_dest}/${_file}"
        fi
    done < <(find contents -type f ! -name '.*' ! -name '*.pyc' ! -name '*.pyo' ! -path '*/__pycache__/*' -print0)

    install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
