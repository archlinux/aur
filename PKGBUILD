# Maintainer: duanluan <duanluan@outlook.com>

pkgname=alma-desktop
_appname=alma
pkgver=0.4.2479
pkgrel=1
pkgdesc='Desktop AI agent harness and GUI client for herdr, repackaged from the official Linux release'
arch=('x86_64' 'aarch64')
url='https://alma.now/'
license=('LicenseRef-Proprietary')
depends=(
  'alsa-lib'
  'gtk3'
  'hicolor-icon-theme'
  'libayatana-appindicator'
  'libsecret'
  'webkit2gtk-4.1'
  'xdg-utils'
)
optdepends=(
  'ffmpeg: H.264 video encoding for remote access'
  'gtk-layer-shell: Wayland layer shell windows'
  'libpulse: PulseAudio audio output'
)
makedepends=('libarchive')
provides=("alma-desktop-bin=${pkgver}")
conflicts=('alma-desktop-bin' 'alma-appimage')
options=('!strip' '!debug' '!lto')
# upstream sha512 x86_64=Ozf3wutRF73Gwj6tZWRJEDUHsAZsYOkJHvms400vt6rGP8wYBcmM1hRk8AmwCVfyZ0BMAOcIWKbR+PcEZARvIw==
# upstream sha512 aarch64=4SYW5EvzL3wBuP9+QkYk/CgY7MX4/1Vl18s625Mm5ZczR/eaS2dYf+6bbxzcme5qSMKBKiF4Vl/sF6fXr5r9mQ==
source_x86_64=(
  "${_appname}-${pkgver}-linux-amd64.deb::https://github.com/yetone/alma-releases/releases/download/v${pkgver}/${_appname}-${pkgver}-linux-amd64.deb"
)
source_aarch64=(
  "${_appname}-${pkgver}-linux-arm64.deb::https://github.com/yetone/alma-releases/releases/download/v${pkgver}/${_appname}-${pkgver}-linux-arm64.deb"
)
noextract=(
  "${_appname}-${pkgver}-linux-amd64.deb"
  "${_appname}-${pkgver}-linux-arm64.deb"
)
sha256sums_x86_64=('81944b78803ce041f42b70102d5a91ae796e3973afa620347dd41e21745cff1b')
sha256sums_aarch64=('d8477cecd665828da387fb12e3bfebca7f69acf9ddc1df10b5b44d3c4a9b8e4b')

package() {
  local deb_arch extract_dir

  case "${CARCH}" in
    x86_64) deb_arch='amd64' ;;
    aarch64) deb_arch='arm64' ;;
    *)
      printf 'unsupported architecture: %s\n' "${CARCH}" >&2
      return 1
      ;;
  esac

  extract_dir="${srcdir}/deb-extract-${CARCH}"
  rm -rf "${extract_dir}"
  install -dm755 "${extract_dir}"
  bsdtar -C "${extract_dir}" -xf "${srcdir}/${_appname}-${pkgver}-linux-${deb_arch}.deb"
  # The deb also carries /opt/Alma/alma, a symlink to /opt/alma/alma left over
  # from an older install location; it is kept so anything still pointing there
  # keeps working.
  bsdtar -C "${pkgdir}" -xf "${extract_dir}/data.tar.gz"

  install -dm755 "${pkgdir}/usr/bin"
  ln -s '/opt/alma/alma' "${pkgdir}/usr/bin/${pkgname}"

  install -Dm644 "${pkgdir}/opt/alma/THIRD_PARTY_NOTICES.md" \
    "${pkgdir}/usr/share/licenses/${pkgname}/THIRD_PARTY_NOTICES.md"
}
