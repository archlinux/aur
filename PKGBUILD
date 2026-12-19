# Maintainer: Neal Peng <vimlinux@proton.me>

pkgname=magnifico-bin
pkgver=1.0.7
pkgrel=1
pkgdesc='Native GNOME disk cleaner built with Rust, GTK 4 and libadwaita (prebuilt RPM)'
arch=('x86_64')
url='https://github.com/wfpaisa/Magnifico'
license=('MIT')
depends=(
    'glibc'
    'gcc-libs'
    'glib2'
    'gtk4'
    'libadwaita>=1.5'
)
optdepends=(
    'pacman-contrib: remove old package versions (paccache)'
    'flatpak: remove unused Flatpak runtimes'
    'docker: remove Docker leftovers'
    'polkit: run system cleanup tasks as root'
)
provides=("magnifico=${pkgver}")
conflicts=('magnifico')
options=('!strip' '!debug')
noextract=("magnifico-${pkgver}-1.x86_64.rpm")

_pkgid='io.github.wfpaisa.Magnifico'
_release="https://github.com/wfpaisa/Magnifico/releases/download/v${pkgver}"

source_x86_64=(
    "${_release}/magnifico-${pkgver}-1.x86_64.rpm"
    "${url}/raw/v${pkgver}/LICENSE"
)
sha256sums_x86_64=('660a2461c28b16de3f4aa5ec5d058cf1071b82e83a42e8e18cfc0b09f916bdd3'
                   '93fc6fa1da7957082d4aeb6212d2be80dbb770ab4b85e276c318682b3a46bed0')

package() {
    bsdtar -xf "${srcdir}/magnifico-${pkgver}-1.x86_64.rpm" -C "${pkgdir}" \
        ./usr/bin/magnifico \
        "./usr/share/applications/${_pkgid}.desktop" \
        "./usr/share/metainfo/${_pkgid}.metainfo.xml" \
        "./usr/share/icons/hicolor/scalable/apps/${_pkgid}.svg" \
        "./usr/share/icons/hicolor/symbolic/apps/${_pkgid}-symbolic.svg"

    install -Dm644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
