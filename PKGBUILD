# Maintainer: lzsnyy <710080675@qq.com>
#
# Repack of the official Linux build published on the MiMo CDN. The download
# page currently exposes only Windows and macOS, but the CDN publishes a Linux
# manifest at
#   https://mimocode-cdn.xiaomimimo.com/mimocode/mimodesktop/manifest.json
# whose platforms["linux-x64-deb"] entry names the deb used here. That URL is
# upstream's own download link for this platform, so take pkgver, _srcver and
# _debbuild from that entry whenever it changes. Upstream also publishes an
# arm64 deb; this package ships the x86_64 build only.

pkgname=mimo-desktop-bin
# Version from the deb control archive. A Debian revision is part of the
# upstream release when present ("26.1107.70703-211"); Arch spells "-" as "_".
pkgver=26.1201.11135
pkgrel=1
# CDN file names omit the Debian revision but append the build number:
# ".../XiaomiMiMo-${_srcver}-x64.${_debbuild}.deb". Both values come from the
# manifest entry named above, and the file name without the build number does
# not exist (HTTP 404), so always copy them from there.
_srcver=26.1201.11135
_debbuild=10001
_debfile="XiaomiMiMo-${_srcver}-x64.${_debbuild}.deb"
_appdir='Xiaomi MiMo'
pkgdesc='Xiaomi MiMo desktop client with built-in AI assistant (official Linux build)'
arch=('x86_64')
url='https://mimo.xiaomimimo.com/desktop/'
license=('LicenseRef-Proprietary')
depends=(
  'alsa-lib'
  'at-spi2-core'
  'gtk3'
  'hicolor-icon-theme'
  'libnotify'
  'libsecret'
  'libxss'
  'libxtst'
  'mesa'
  'nss'
  'systemd-libs'
  'util-linux-libs'
  'xdg-utils'
)
optdepends=('libappindicator-gtk3: tray icon support')
makedepends=('gcc' 'imagemagick' 'libarchive' 'ttf-dejavu')
install="${pkgname}.install"
conflicts=('mimo-desktop')
provides=("mimo-desktop=${pkgver}")
options=('!strip')
source=('envguard.c' 'mimo-desktop-bin.sh')
source_x86_64=("${_debfile}::https://mimocode-cdn.xiaomimimo.com/mimocode/mimodesktop/${_debfile}")
noextract=("${_debfile}")
sha256sums=('2b780d88d12f498a1f1b1531699e297dbda1c18116d01f365f04944e8e1d5828'
            'e053fc7730dddc15497bfe29f5e94afa98ab2d4b96ded7ce4036a21cebb4181c')
sha256sums_x86_64=('2385bb4e9963727fbb97abdbab5bb6683d9e7c55cc8d58c34b812a29b0302ab6')

build() {
  # Older builds serialised the built-in agent prompts (four ~37 KiB copies)
  # plus provider settings into MIMOCODE_CONFIG_CONTENT, ~155 KiB in total.
  # Linux caps a single environment string at MAX_ARG_STRLEN (128 KiB), so every
  # execve() after that variable was set failed with E2BIG: renderers died with
  # exit 127 (render-process-gone abnormal-exit 32512) and the app reported the
  # sign-in page as a network failure. 26.1201 writes each prompt to a file and
  # keeps only a "{file:...}" reference in the variable, so a stock install
  # stays far below the limit and envguard.so is now a fallback: it drops any
  # oversized string from child-process environments while the browser process
  # keeps the value it reads in-process, exactly as the app's own
  # child-environment helper does.
  "${CC:-cc}" ${CFLAGS} -fPIC ${LDFLAGS} -shared -o "${srcdir}/envguard.so" \
    "${srcdir}/envguard.c"
}

# 上游国内版与国际版共用同一张 logo；国内版右下角合成 CN 角标以便区分。
_badge_icon() {
  local src="$1" dst="$2" size="$3" label="${4:-CN}" bg="${5:-#C8102E}"
  local bw pad ring pointsize tmp
  bw=$(( size * 30 / 100 )); [ "$bw" -lt 7 ] && bw=7
  pad=$(( size * 5 / 100 )); [ "$pad" -lt 1 ] && pad=1
  ring=$(( bw / 12 )); [ "$ring" -lt 1 ] && ring=1
  pointsize=$(( bw * 45 / 100 )); [ "${#label}" -ge 4 ] && pointsize=$(( bw * 27 / 100 ))
  [ "$pointsize" -lt 4 ] && pointsize=4
  tmp="$(mktemp --suffix=.png)"
  install -dm755 "$(dirname "${dst}")"
  magick -size "${bw}x${bw}" xc:none \
    -fill white -draw "circle $(( bw / 2 )),$(( bw / 2 )) $(( bw / 2 )),0" \
    -fill "${bg}" -draw "circle $(( bw / 2 )),$(( bw / 2 )) $(( bw / 2 )),${ring}" \
    -gravity center -font DejaVu-Sans-Bold -pointsize "${pointsize}" \
    -fill white -annotate +0+0 "${label}" "${tmp}" || return 1
  install -dm755 "$(dirname "${dst}")"
  magick "${src}" -resize "${size}x${size}" \
    "${tmp}" -gravity southeast -geometry "+${pad}+${pad}" -composite "${dst}"
  rm -f "${tmp}"
}

package() {
  local _extractdir _icon _size _debver _missing=() _path
  _extractdir="$(mktemp -d)"

  bsdtar -C "${_extractdir}" -xf "${srcdir}/${_debfile}"
  bsdtar -C "${_extractdir}" -xf "${_extractdir}/control.tar.xz"
  bsdtar -C "${_extractdir}" -xf "${_extractdir}/data.tar.xz"

  # The deb's control Version is the upstream release; a mismatch means the
  # package would report a version it does not contain. Debian spells a
  # revision with "-", Arch with "_" (see the note next to pkgver).
  _debver="$(sed -n 's/^Version:[[:space:]]*//p' "${_extractdir}/control")"
  [[ "${_debver//-/_}" == "${pkgver}" ]] || {
    printf 'error: deb control Version "%s" does not match pkgver "%s"\n' \
      "${_debver}" "${pkgver}" >&2
    return 1
  }

  # Everything below addresses these paths; fail here with the names instead of
  # dying in cp/sed/install further down if upstream reshuffles the payload.
  for _path in \
    "opt/${_appdir}/xiaomi-mimo-desktop" \
    "opt/${_appdir}/chrome-sandbox" \
    "opt/${_appdir}/resources/app.asar" \
    "opt/${_appdir}/resources/apparmor-profile" \
    'usr/share/applications/xiaomi-mimo.desktop' \
    'usr/share/icons/hicolor/512x512/apps/xiaomi-mimo-desktop.png'; do
    [[ -e "${_extractdir}/${_path}" ]] || _missing+=("${_path}")
  done
  if (( ${#_missing[@]} )); then
    printf 'error: deb payload lacks expected path(s): %s\n' \
      "${_missing[*]}" >&2
    return 1
  fi

  install -dm755 \
    "${pkgdir}/opt" \
    "${pkgdir}/usr/bin" \
    "${pkgdir}/usr/lib/${pkgname}" \
    "${pkgdir}/usr/share/applications" \
    "${pkgdir}/usr/share/icons/hicolor"

  cp -a "${_extractdir}/opt/${_appdir}" "${pkgdir}/opt/"

  # Upstream ships a single 512x512 PNG (it used to be 1024x1024), and
  # hicolor-icon-theme's index.theme only lists directories up to 512x512, so
  # a launcher asking for any of the usual sizes finds nothing and falls back
  # to a missing icon. Derive the indexed sizes from the source image.
  _icon="${_extractdir}/usr/share/icons/hicolor/512x512/apps/xiaomi-mimo-desktop.png"
  _badge_icon "${_icon}" \
    "${pkgdir}/usr/share/icons/hicolor/512x512/apps/${pkgname}.png" 512
  for _size in 256 128 64 48 32 24 16; do
    _badge_icon "${_icon}" \
      "${pkgdir}/usr/share/icons/hicolor/${_size}x${_size}/apps/${pkgname}.png" "${_size}"
  done

  # Keep upstream's desktop file name: it is what the app declares as
  # "desktopName" in app.asar and what Wayland uses as the app id.
  install -Dm644 "${_extractdir}/usr/share/applications/xiaomi-mimo.desktop" \
    "${pkgdir}/usr/share/applications/xiaomi-mimo.desktop"
  sed -i \
    -e 's|^Exec=.*|Exec=/usr/bin/mimo-desktop-bin %U|' \
    -e "s|^Icon=.*|Icon=${pkgname}|" \
    "${pkgdir}/usr/share/applications/xiaomi-mimo.desktop"

  install -Dm755 "${srcdir}/envguard.so" "${pkgdir}/usr/lib/${pkgname}/envguard.so"
  install -Dm755 "${srcdir}/mimo-desktop-bin.sh" "${pkgdir}/usr/bin/${pkgname}"
  chmod 0755 "${pkgdir}/opt/${_appdir}/chrome-sandbox"

  install -Dm644 "${_extractdir}/opt/${_appdir}/LICENSE.electron.txt" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.electron.txt"
  install -Dm644 "${_extractdir}/opt/${_appdir}/LICENSES.chromium.html" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSES.chromium.html"

  if [[ -f "${_extractdir}/usr/share/doc/xiaomi-mimo-desktop/changelog.gz" ]]; then
    install -Dm644 "${_extractdir}/usr/share/doc/xiaomi-mimo-desktop/changelog.gz" \
      "${pkgdir}/usr/share/doc/${pkgname}/changelog.gz"
  fi

  rm -rf "${_extractdir}"
}
