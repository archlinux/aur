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
pkgver=26.1209.91715
pkgrel=1
# CDN file names omit the Debian revision but append the build number:
# ".../XiaomiMiMo-${_srcver}-x64.${_debbuild}.deb". Both values come from the
# manifest entry named above, and the file name without the build number does
# not exist (HTTP 404), so always copy them from there.
_srcver=26.1209.91715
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
  'ac1e0cc3b9e109b3cc21c637bfea455155d336bf6f8544a65b2c91e75fde6b7e'
  '703177e5877672084fc2e7f665f43ae77631a1dcb2ddec5fa6b0e07f78d4b0ac'
  'd3a25c9776ecce5ca27b29c121aea8b511529ec97b2f2e3a3d0fa2dc8994e351'
  'b4c0f745de73753db0d892e4ee2f6fee5ebd98ea24c3be9a60130e99b9346e7f'
  'cdb66e805265d119ca4ea23da736fe5c1e8525ee6d0b404f820da3db8dfd3243'
  '7ae88709ba2c5a6c5395646fa9b88288958705e6228dfac00ae6e9bd3b80f955'
  '0bd40cab03c03d6a406f16077da7e1d712469b0ca70a7809d6ddae93f10ac726'
  '3e64d150a4ace54abfde674ffc10d9e936cb0ad880d6177ea48b8ef2f5d90d88'
  'baeac46371611336b9b180c1d45e237a6159493a77adaaab6aa4640f237fddab'
)
sha256sums_x86_64=('0c48e53a96281261a29b541fb4bdb6dd02b22e4b3be9c0bc61c42d9ba5f0044c')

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
