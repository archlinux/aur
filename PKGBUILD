# Maintainer: AlphaJack <alphajack at tuta dot io>

pkgname="sixng-bin"
_pkgname="sixng"
pkgver=0.58.1
pkgrel=1
pkgdesc="Asset extractor for Grand Theft Auto VI RPF9 archives"
arch=("x86_64")
url="https://github.com/holdmysocks/SixNG"
license=("GPL-3.0-only")
depends=("alsa-lib" "glibc" "hicolor-icon-theme" "libgcc" "libxkbcommon" "vulkan-icd-loader")
optdepends=("wayland: Wayland session"
            "libx11: X11 session"
            "libxcursor: X11 session"
            "libxi: X11 session"
            "libglvnd: OpenGL fallback when Vulkan is unavailable"
            "xdg-desktop-portal: file dialogs in sixng-gui")
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=("!strip" "!debug")
source=("SixNG-v${pkgver}-linux-x64.tar.gz::${url}/releases/download/v${pkgver}/SixNG-v${pkgver}-linux-x64.tar.gz"
        "${_pkgname}-${pkgver}-icon.svg::https://raw.githubusercontent.com/holdmysocks/SixNG/v${pkgver}/assets/logo/sixng_icon.svg"
        "${_pkgname}-gui.desktop")
sha256sums=('9e559a6c09fb6162d47a2f7368bc610582073c5f7cf067f4ce18f4a658e4bad4'
            '0df5dece8c8a90bf641589407de2650a03c5b9dd4a7d3d11969bfa4e9646b12f'
            '9273fb68b8010126d1bc8e5de36ad2124a28e713c7f48285511af4398a8a5034')

package() {
  cd "SixNG-v${pkgver}-linux-x64"
  install -D -m "755" -t "${pkgdir}/usr/bin" "sixng" "sixng-gui"
  install -D -m "644" -t "${pkgdir}/usr/share/doc/${_pkgname}" "README.md" "RUST_DEPENDENCIES.txt" "THIRD_PARTY_NOTICES.md"
  install -D -m "644" "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -D -m "644" "${srcdir}/${_pkgname}-${pkgver}-icon.svg" "${pkgdir}/usr/share/icons/hicolor/scalable/apps/${_pkgname}.svg"
  install -D -m "644" "${srcdir}/${_pkgname}-gui.desktop" "${pkgdir}/usr/share/applications/${_pkgname}-gui.desktop"
}
