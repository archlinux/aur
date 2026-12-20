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
pkgver=26.1218.181730
pkgrel=1
# CDN file names omit the Debian revision but append the build number:
# ".../XiaomiMiMo-${_srcver}-x64.${_debbuild}.deb". Both values come from the
# manifest entry named above, and the file name without the build number does
# not exist (HTTP 404), so always copy them from there.
_srcver=26.1218.181730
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
makedepends=('gcc' 'libarchive')
install="${pkgname}.install"
conflicts=('mimo-desktop')
provides=("mimo-desktop=${pkgver}")
options=('!strip')
source=(
  'envguard.c'
  'mimo-desktop-bin.sh'
  'mimo-desktop-bin-16.png'
  'mimo-desktop-bin-22.png'
  'mimo-desktop-bin-24.png'
  'mimo-desktop-bin-32.png'
  'mimo-desktop-bin-48.png'
  'mimo-desktop-bin-64.png'
  'mimo-desktop-bin-128.png'
  'mimo-desktop-bin-256.png'
  'mimo-desktop-bin-512.png'
)
source_x86_64=("${_debfile}::https://mimocode-cdn.xiaomimimo.com/mimocode/mimodesktop/${_debfile}")
noextract=("${_debfile}")
sha256sums=(
  '2b780d88d12f498a1f1b1531699e297dbda1c18116d01f365f04944e8e1d5828'
  'e053fc7730dddc15497bfe29f5e94afa98ab2d4b96ded7ce4036a21cebb4181c'
  '1827b140acca5e83cdd60ce1ae061f5dc7fee473c8987816d42e182194d943a8'
  'ec8e551898b62d37f6f74ca51bd9d7a3688a95ff0c685a3f584dabd1faaf228f'
  '4c27bf0e03db48eb9e8d3c597a77906f1c27fc476665604309d7d6b9929e026c'
  'bebfd419686b52734cb34f9544ec891e8b52e7062a0724a2bcc85364a4d1e14f'
  'a7dcec9b5a8539e7997ff20407805eb15af5e34fba7ce9f518d255d241b2aed9'
  '0e76c1b619f8096f7dc7954f37d19631d51e984f7afa4f7719c19fe7eaa660e4'
  '9f46d67b61aa3e15f003ff486bddea2fafeb5ea72fd600afea6b123f6ac3a53b'
  '3a02c404108777c5a444de018c27702c7118b4cb105c5c22331012c60057704e'
  '4cb67c9a57a66131eb9b495bd7f0d29153f1c6df5ce0c707c279b19861438b9b'
)
sha256sums_x86_64=('607c12fd6af0d59a59002bd1dbbc5471e57d2f1bca0adab3aedc68f085c52267')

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

package() {
  local _extractdir _size _debver _missing=() _path
  _extractdir="$(mktemp -d)"

  bsdtar -C "${_extractdir}" -xf "${srcdir}/${_debfile}"
  bsdtar -C "${_extractdir}" -xf "${_extractdir}/control.tar.xz"
  bsdtar -C "${_extractdir}" -xf "${_extractdir}/data.tar.xz"

  # The deb's control Version is the upstream release; a mismatch means the
  # package would report a version it does not contain. Debian spells a
  # revision with "-", Arch with "_" (see the note next to pkgver).
  _debver="$(sed -n 's/^Version:[[:space:]]*//p' "${_extractdir}/control")"
  # 26.1209.91715 起上游把内部构建号写进 control Version（如 -2554），发布号
  # 仍是 pkgver 前缀；只允许这种"纯数字构建号后缀"，其余不匹配仍然失败。
  case "${_debver}" in
    "${pkgver}" | "${pkgver}"-[0-9]*) ;;
    *)
    printf 'error: deb control Version "%s" does not match pkgver "%s"\n' \
      "${_debver}" "${pkgver}" >&2
      return 1
      ;;
  esac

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

  # Install confirmed offline artwork without adding another badge.
  for _size in 16 22 24 32 48 64 128 256 512; do
    install -Dm644 "${srcdir}/mimo-desktop-bin-${_size}.png" \
      "${pkgdir}/usr/share/icons/hicolor/${_size}x${_size}/apps/mimo-desktop-bin.png"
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
