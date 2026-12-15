# Maintainer: hoywu <wu_git [at-symbol] outlook [dot] com>

pkgname=futubull-desktop-bin
pkgver=16.43.27908
pkgrel=1
pkgdesc="Desktop trading platform for Hong Kong, US and mainland Chinese markets"
arch=('x86_64')
url="https://www.futunn.com/download/linux"
license=('LicenseRef-Futubull-Proprietary')
depends=(
  'alsa-lib'
  'at-spi2-core'
  'bzip2'
  'cairo'
  'dbus'
  'expat'
  'freetype2'
  'glib2'
  'glibc'
  'gst-plugins-base-libs'
  'gstreamer'
  'hicolor-icon-theme'
  'libcups'
  'libdrm'
  'libgcc'
  'libglvnd'
  'libice'
  'libmng'
  'libpulse'
  'libsm'
  'libstdc++'
  'libx11'
  'libxcb'
  'libxcomposite'
  'libxcrypt-compat'
  'libxdamage'
  'libxext'
  'libxfixes'
  'libxkbcommon'
  'libxkbcommon-x11'
  'libxrandr'
  'mesa'
  'nspr'
  'nss'
  'pango'
  'sh'
  'sqlite'
  'xcb-util-image'
  'xcb-util-keysyms'
  'xcb-util-renderutil'
  'xcb-util-wm'
  'xdg-utils'
  'xz'
  'zlib'
  'zstd'
)
makedepends=('jq' 'patchelf')
optdepends=(
  'db5.3: Berkeley DB in the bundled Python environment'
  'libffi6: ctypes in the bundled Python environment'
  'libtiff5: TIFF image support in the bundled Qt plugin'
  'ncurses5-compat-libs: curses in the bundled Python environment'
  'openssl-1.1: TLS in the bundled Python environment'
  'readline7: interactive editing in the bundled Python environment'
  'tk: Tkinter in the bundled Python environment'
)
conflicts=('ftnn-desktop')
options=('strip' '!debug')

_deb="FTNN_desktop_${pkgver}_amd64.deb"
_terms=futubull-terms-20240813.js
source=(
  "https://softwaredownload.futunn.com/${_deb}"
  "${_terms}::https://static.futunn.com/web_basic_protocol/assets/scripts/11.834d47254e.js"
  'futubull.desktop'
  'futubull.sh'
)
sha256sums=('4ff64fbd3060e01df20b3b652b8bf9a4fca005b927704a3150590dd33f654b18'
            '12d0704168506616a6f58c3996e0c0984a2ee989bb8daf78d369b6cd02e51ad4'
            'eb8d18e5465613714e5829c6ee1534eee60df8fc4b5eba40c5deb9512c868e1e'
            '4d0e0f28295ff07c3d9b1f583d458a2e94f72f02ad133abc514c034a8dd3e48d')

prepare() {
  # Extract both Chinese texts from the versioned asset behind /about/services.
  # The HTML page itself includes a different device ID on each request.
  jq -Rers '
    [scan("s\\._v\\((\"[^\"]*\")\\)") | .[0] | fromjson]
    | select(map(select(startswith("最近更新："))) | length == 2)
    | map(if . == " " then "\n" elif startswith("最近更新：") then "\n" + . else . end)
    | join("") | ltrimstr("\n")
  ' "${_terms}" > TERMS
}

package() {
  local payload file rpath
  local app="${pkgdir}/opt/futubull-desktop"
  payload=$(bsdtar -tf "${_deb}" 'data.tar.*')
  bsdtar -xf "${payload}" -C "${pkgdir}" ./opt/FTNN
  mv "${pkgdir}/opt/FTNN" "${app}"
  # Use Arch's C++ runtime so the system graphics drivers can load their ABI.
  rm "${app}"/{Launch,libgcc_s.so.1,libstdc++.so.6}
  patchelf --clear-execstack "${app}/CrashReporter"

  # Remove the current directory and upstream build paths from ELF searches.
  for file in "${app}"/{FTNN,FTWebRender,OpenAPIHost,OpenAPIDocsConsole,lib*.so*}; do
    rpath=$(patchelf --print-rpath "${file}")
    if [[ $rpath == */data/* || $rpath == */home/* || $rpath == *::* || $rpath == .:* ]]; then
      patchelf --set-rpath '$ORIGIN' "${file}"
    fi
  done

  # The Debian archive contains duplicate copies instead of SONAME symlinks.
  for file in "${app}"/libicu*.so.60; do
    if cmp -s "${file}" "${file}.2"; then
      ln -sf "${file##*/}.2" "${file}"
    fi
  done

  install -Dm755 futubull.sh "${pkgdir}/usr/bin/futubull-desktop"
  install -Dm644 futubull.desktop "${pkgdir}/usr/share/applications/futubull-desktop.desktop"
  install -Dm644 "${app}/app.png" \
    "${pkgdir}/usr/share/icons/hicolor/512x512@2/apps/futubull-desktop.png"

  install -Dm644 TERMS "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "${app}"/{license.txt,xxHash_license.txt} \
    -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
