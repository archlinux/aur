# Maintainer: lzsnyy <710080675@qq.com>
#
# Repack of the official overseas Linux build (Xiaomi MiMo AI). Xiaomi ships
# two separate Linux debs: the domestic client under mimocode/mimodesktop and
# the overseas one under mimocode/mimodesktopai. They differ in product name,
# install prefix, URI scheme and icon, so each gets its own package and the two
# can be installed side by side.
#
# The download page exposes only Windows and macOS, but the CDN publishes a
# Linux manifest at
#   https://mimocode-cdn.xiaomimimo.com/mimocode/mimodesktopai/manifest.json
# whose platforms["linux-x64-deb"] entry names the deb used here, so take pkgver,
# _srcver and _debbuild from that entry whenever it changes. Upstream also
# publishes an arm64 deb; this package ships the x86_64 build only.

pkgname=mimo-desktop-intl-bin
pkgver=26.1209.91715
pkgrel=1
# CDN file names omit the Debian revision but append the build number:
# ".../XiaomiMiMo-AI-${_srcver}-x64.${_debbuild}.deb". The name without the
# build number does not exist (HTTP 404).
_srcver=26.1209.91715
_debbuild=10001
_debfile="XiaomiMiMo-AI-${_srcver}-x64.${_debbuild}.deb"
_appdir='Xiaomi MiMo AI'
pkgdesc='Xiaomi MiMo AI desktop client with built-in AI assistant (official overseas Linux build)'
arch=('x86_64')
url='https://mimo-ai.xiaomimimo.com/desktop/'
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
makedepends=('libarchive')
install="${pkgname}.install"
conflicts=('mimo-desktop-ai')
provides=("mimo-desktop-ai=${pkgver}")
options=('!strip')
source=(
  "${pkgname}.sh"
  'envguard.c'
  'mimo-desktop-intl-bin-16.png'
  'mimo-desktop-intl-bin-22.png'
  'mimo-desktop-intl-bin-24.png'
  'mimo-desktop-intl-bin-32.png'
  'mimo-desktop-intl-bin-48.png'
  'mimo-desktop-intl-bin-64.png'
  'mimo-desktop-intl-bin-128.png'
  'mimo-desktop-intl-bin-256.png'
  'mimo-desktop-intl-bin-512.png'
)
source_x86_64=("${_debfile}::https://mimocode-cdn.xiaomimimo.com/mimocode/mimodesktopai/${_debfile}")
noextract=("${_debfile}")
sha256sums=(
  '7df2fa70aeaa6e96ac883012f077c73d37800f4839f5517e8c093e0c7ae6cff6'
  '2b780d88d12f498a1f1b1531699e297dbda1c18116d01f365f04944e8e1d5828'
  '0fc30c45b99c8331a23a92fc181c6e8a2e0ab2c268eb1445ad4f73bb8e230164'
  'db07fb54762b1160f96902545262380756586193a198c8a78bce2c22a3d84067'
  'fc8c675c7d4cb7ae429fd494d86a5b77e74659d1c5de91c36b8382de3833a118'
  '8ad3cc6b5c12555578f284b463f0c5d15519227c26cec8f5f51748e6a51cd458'
  '574a5e2cb27c66ffbd206e4739fdf403f76e67340d9d3163f17b7483a443e002'
  '8da2481d19b0f700f36a270d5520e496f051eb79494be4cac27a90abb8e163f7'
  '39a31a29b9ec3c17e47cc950a81185dd14dfef6df9bd09a861cd6c214f45dfef'
  '3ff749f1710f3b1980f73fc9146aaea6c69f6580ccf068289239feecb86e2492'
  'c1e82431f63e3bb9f751b4be4729edfc8670e90d7214eb3e7c60d436cca274b2'
)
sha256sums_x86_64=('1cfa5d72ba2a03adb43f16e1fc57a658c92a0c83d865546bad1220d6fc0bbb2e')

build() {
  # Fallback only: see envguard.c. Recent builds keep the agent prompts in
  # files, so the configuration string stays below MAX_ARG_STRLEN; the guard
  # drops any oversized string before Chromium spawns a child, while the app
  # itself reads it in-process, exactly as its own child-environment helper
  # does.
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
  # revision with "-", Arch with "_" (as in the domestic package).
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
    "opt/${_appdir}/xiaomi-mimo-desktop-ai" \
    "opt/${_appdir}/chrome-sandbox" \
    "opt/${_appdir}/resources/app.asar" \
    "opt/${_appdir}/resources/apparmor-profile" \
    'usr/share/applications/xiaomi-mimo-ai.desktop' \
    'usr/share/icons/hicolor/512x512/apps/xiaomi-mimo-desktop-ai.png'; do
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
    install -Dm644 "${srcdir}/mimo-desktop-intl-bin-${_size}.png" \
      "${pkgdir}/usr/share/icons/hicolor/${_size}x${_size}/apps/mimo-desktop-intl-bin.png"
  done

  # Keep upstream's desktop file name: it is what the app declares as
  # "desktopName" in app.asar and what Wayland uses as the app id.
  install -Dm644 "${_extractdir}/usr/share/applications/xiaomi-mimo-ai.desktop" \
    "${pkgdir}/usr/share/applications/xiaomi-mimo-ai.desktop"
  sed -i \
    -e 's|^Exec=.*|Exec=/usr/bin/mimo-desktop-intl-bin %U|' \
    -e "s|^Icon=.*|Icon=${pkgname}|" \
    "${pkgdir}/usr/share/applications/xiaomi-mimo-ai.desktop"

  install -Dm755 "${srcdir}/envguard.so" "${pkgdir}/usr/lib/${pkgname}/envguard.so"
  install -Dm755 "${srcdir}/${pkgname}.sh" "${pkgdir}/usr/bin/${pkgname}"
  chmod 0755 "${pkgdir}/opt/${_appdir}/chrome-sandbox"

  install -Dm644 "${_extractdir}/opt/${_appdir}/LICENSE.electron.txt" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.electron.txt"
  install -Dm644 "${_extractdir}/opt/${_appdir}/LICENSES.chromium.html" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSES.chromium.html"

  if [[ -f "${_extractdir}/usr/share/doc/xiaomi-mimo-desktop-ai/changelog.gz" ]]; then
    install -Dm644 "${_extractdir}/usr/share/doc/xiaomi-mimo-desktop-ai/changelog.gz" \
      "${pkgdir}/usr/share/doc/${pkgname}/changelog.gz"
  fi

  rm -rf "${_extractdir}"
}
