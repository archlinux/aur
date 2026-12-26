pkgname=clash-nyanpasu-bin
_pkgname=clash-nyanpasu
_upstream_tag=v2.0.1
_source_url_x86_64=https://github.com/libnyanpasu/clash-nyanpasu/releases/download/v2.0.1/Clash.Nyanpasu_2.0.1_amd64.deb
_source_url_aarch64=https://github.com/libnyanpasu/clash-nyanpasu/releases/download/v2.0.1/Clash.Nyanpasu_2.0.1_arm64.deb
pkgver=2.0.1
pkgrel=2
pkgdesc="A Clash GUI based on tauri. Clash Nyanpasu! (∠・ω< )⌒☆​"
arch=('x86_64' 'aarch64')
url="https://github.com/LibNyanpasu/clash-nyanpasu"
license=('GPL3')
options=('!strip' '!debug')
depends=(webkit2gtk-4.1 gtk3 libayatana-appindicator xdg-utils mihomo)
makedepends=('libarchive')
conflicts=('clash-nyanpasu-git' 'clash-nyanpasu-appimage' 'clash-nyanpasu')
provides=('clash-nyanpasu')
optdepends=('clash-rs: custom protocol network proxy, coding with rust')
source_x86_64=("${_pkgname}-${pkgver}-x86_64.deb::${_source_url_x86_64}")
source_aarch64=("${_pkgname}-${pkgver}-aarch64.deb::${_source_url_aarch64}")
sha256sums_x86_64=('7dd1090fab522cc1dcef3696a1fc06e5e3fe534804c939bed98d1a5dacd070ed')
sha256sums_aarch64=('f112c5d3cdf4ced064f63d5b2af02b1c996ee54a2cae2e2274fa4147b5747216')

package() {
  local -a data_archives=("${srcdir}"/data.tar.*)
  if (( ${#data_archives[@]} != 1 )) || [[ ! -f ${data_archives[0]} ]]; then
    printf '%s\n' 'Expected exactly one Debian data archive' >&2
    return 1
  fi
  bsdtar -xf "${data_archives[0]}" -C "${pkgdir}"
  # gtk-update-icon-cache rejects icon names containing spaces.
  local icon
  for icon in "${pkgdir}"/usr/share/icons/hicolor/*/apps/'Clash Nyanpasu.png'; do
    [[ -f $icon ]] || continue
    mv "$icon" "${icon%/*}/${_pkgname}.png"
  done
  sed -i "s/^Icon=Clash Nyanpasu$/Icon=${_pkgname}/" "${pkgdir}"/usr/share/applications/*.desktop
  rm -f "${pkgdir}"/usr/bin/{clash,mihomo,clash-rs,mihomo-alpha,clash-rs-alpha,meow,meow-alpha}
  # thanks https://aur.archlinux.org/clash-meta-is-mihomo.git
}
