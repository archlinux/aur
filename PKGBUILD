# Maintainer: terusus <terusus plus aur dot archlinux at gmail dot com>

pkgname=streamtube-bin
pkgver=1.0.6
pkgrel=1
pkgdesc='Native YouTube client with SponsorBlock, DeArrow and Return YouTube Dislike'
arch=('x86_64')
url='https://github.com/Avaneesh-Inamdar/Stream-Tube-Desktop'
license=('MIT')
options=('!debug')
depends=(
  'fontconfig'
  'freetype2'
  'gcc-libs'
  'glibc'
  'libx11'
  'libxcb'
  'libxkbcommon'
  'mpv'
  'openssl'
  'vulkan-icd-loader'
  'wayland'
  'zstd'
)
optdepends=(
  'ffmpeg: recommended for video processing and downloads'
  'yt-dlp: recommended for downloading and stream extraction fallback'
)
provides=('streamtube')
conflicts=('streamtube')

_archive="StreamTube-${pkgver}-linux-x86_64.tar.gz"
_release_url="https://github.com/Avaneesh-Inamdar/Stream-Tube-Desktop/releases/download/v${pkgver}"
source=(
  "${_archive}::${_release_url}/${_archive}"
  "SHA256SUMS.txt::${_release_url}/SHA256SUMS.txt"
)
# The archive is checked against the SHA256SUMS.txt file published with the
# same upstream release in prepare(). The manifest itself is fetched over HTTPS.
sha256sums=('SKIP' 'SKIP')

prepare() {
  cd "${srcdir}"

  local expected=''
  local hash filename
  while read -r hash filename; do
    filename="${filename#\*}"
    if [[ "${filename}" == "${_archive}" ]]; then
      expected="${hash}"
      break
    fi
  done < SHA256SUMS.txt

  if [[ ! "${expected}" =~ ^[[:xdigit:]]{64}$ ]]; then
    error "Could not find a valid SHA-256 entry for ${_archive} in SHA256SUMS.txt"
    return 1
  fi

  printf '%s  %s\n' "${expected}" "${_archive}" | sha256sum --check --status - || {
    error "SHA-256 verification failed for ${_archive}"
    return 1
  }
}

package() {
  local appdir="${srcdir}/StreamTube-${pkgver}-linux-x86_64"
  local install_dir="${pkgdir}/opt/streamtube-bin"
  local desktop_file="${pkgdir}/usr/share/applications/streamtube.desktop"

  # Install the executable and its app icon together under /opt.
  install -Dm755 "${appdir}/streamtube" "${install_dir}/streamtube"
  install -Dm644 "${appdir}/streamtube.png" "${install_dir}/streamtube.png"

  # Install upstream documentation and license in standard Arch locations.
  install -Dm644 "${appdir}/README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
  install -Dm644 "${appdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"

  # Keep the upstream desktop metadata, but point Exec and Icon into /opt.
  install -Dm644 "${appdir}/streamtube.desktop" "${desktop_file}"
  sed -i -e 's|^Exec=streamtube %u$|Exec=/opt/streamtube-bin/streamtube %u|' -e 's|^Icon=streamtube$|Icon=/opt/streamtube-bin/streamtube.png|' "${desktop_file}"
}
