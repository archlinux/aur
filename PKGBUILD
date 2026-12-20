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
pkgver=26.1218.181730
pkgrel=1
# CDN file names omit the Debian revision but append the build number:
# ".../XiaomiMiMo-AI-${_srcver}-x64.${_debbuild}.deb". The name without the
# build number does not exist (HTTP 404).
_srcver=26.1218.181730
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
  '5eb6f0a96fcbc9634b69cc7e39ffb68f336568b1b8428d4c6060825786838153'
  '5e09a862abccf365b1437e290527ce9061832cdf305b2103a28b0071ebbe4fcd'
  '6e4473f4193d5e677ac4396cd91c77424f0ad25dfe751460bd8d13d2a765c175'
  '928592c48d9de1fda168fb24f98f2d4793982640500f8954e541a6be190ebfe0'
  '07466dd07453ee421d2e7d78d7de17a2ca6587ebb944bc6a4bf214c9d3c5fa5b'
  '5cc0cd11639becab567fc235a4a7aef62fa9972637a9be26a7a1de2695337434'
  '71d77d37e5808842fdb8dd5d34eb36daffc09e4cbf478019222f688c04a13f57'
  'ca9add6d4d8c5dfa68b7412938ddcb4812f4bfb884888b9a9bddfbefb8de0486'
  '34d2108a34562d28f4283dc74330ac9a93945b23053d3dfd1b8af01159f2a7fa'
)
sha256sums_x86_64=('6359e135ac5f8bbc9195c4e2b4f94c4cf2bc577da77166ca2af58f9c5a01508e')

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
