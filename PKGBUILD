# Maintainer: lzsnyy <710080675@qq.com>
#
# Global Z.ai edition of ZCode, repacked from the official Linux deb.
#
# Upstream ships one build with three OAuth login sources (BigModel, Z.ai CN,
# Z.ai global) and picks one at runtime. This package rebuilds the asar with
# only the global Z.ai factory left, so the login is locked to the global
# account; zcode-cn-bin pins BigModel and zcode-zai-cn-bin pins Z.ai CN. UI
# language follows the system locale.
#
# The canonical "zcode.desktop" id is owned by zcode-cn-bin: the app looks for
# a system-level entry with that exact name and, when it is missing, writes
# ~/.local/share/applications/zcode.desktop itself, pointing at the raw binary
# with none of the wrapper environment. Keeping the name on the domestic
# package prevents that. This package registers "zcode-intl.desktop" instead.
#
# zcode:// is baked into the app and shared by all editions; whichever package
# registers last owns the handler.
#
# Upstream publishes x86_64 and aarch64 debs with identical naming, so every
# architecture is pinned separately below.

pkgname=zcode-intl-bin
pkgver=4.2.1_11467
pkgrel=2
pkgdesc='ZCode — agentic development environment for GLM (official Linux build, Z.ai global login only)'
arch=('x86_64' 'aarch64')
url='https://zcode.z.ai/'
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
makedepends=('asar' 'libarchive' 'nodejs')
install="${pkgname}.install"
conflicts=('zcode' 'z-code-bin' 'zcode-bin' 'zcode-desktop-bin')
provides=('zcode')
options=('!strip')
source=(
  "${pkgname}.sh"
  'patch.cjs'
  'zcode-16.png'
  'zcode-22.png'
  'zcode-24.png'
  'zcode-32.png'
  'zcode-48.png'
  'zcode-64.png'
  'zcode-128.png'
  'zcode-256.png'
  'zcode-512.png'
  'zcode-1024.png'
)
source_x86_64=("ZCode-4.2.1-linux-x64.deb::https://cdn-zcode.z.ai/zcode/electron/releases/4.2.1/linux-x64/ZCode-4.2.1-linux-x64.deb")
source_aarch64=("ZCode-4.2.1-linux-arm64.deb::https://cdn-zcode.z.ai/zcode/electron/releases/4.2.1/linux-arm64/ZCode-4.2.1-linux-arm64.deb")
noextract=('ZCode-4.2.1-linux-x64.deb' 'ZCode-4.2.1-linux-arm64.deb')
sha256sums=(
  'ab210858bfe149fe257d70c1fb3d9690891c0d091aa0c43faf35dd61ff1c4453'
  'fce42a4e7a25700b43c8c4407ce3a205458dbe5f9c52f6de38c07b0c65579b43'
  'b9446187fd4c1e173fb75193748a894d46b97fa7a2b11d67a83b0cfb0207ea81'
  '1de856fabb7181f888159fd54408a3c2cc4ee7130af790715cdbc0e71d880fca'
  'e64c89d4895b992b099320789e993f6a8a9f14eb8cf06d96b18cf1fd996086c9'
  'bd4910e79894ade665fc1a39916ffb476e39664bb24b4515cc69fb3d714e3ac1'
  'b182708862e2df54be12494128711f7e9d087f26a0f9f98b880a764985ea9676'
  '7963dd4b0f1205331120c6426e1aed9649265082cba6c44a235b6e3fce4632a1'
  '916015c18cd9b77e6b24b17b7916dd1a859b615e731f1eba7860ecc947b5e410'
  'abcaa5a1c1de29c51f48c1c29588057b6395fface399cbc0065b5c8b83c7d266'
  '5ee103986f566fcdd61ba39fdaff0118cfecbbf0444e32ef5db60be601e79bee'
  'f3ce7e487434fee465f56525bba3c618f58f6e673eaed20768f3ca6930aca11f'
)
sha256sums_x86_64=('0459ab8d321affa6df302b283997637c097a343a17ff8de9bdd8d0081e5fb087')
sha256sums_aarch64=('6038ff0b7a92e846fe5b6b81c9f4f4fd87a2d92de59e184691d9739fd88832a4')

package() {
  local _extractdir _data _size _arch
  _extractdir="$(mktemp -d)"
  case "${CARCH}" in
    x86_64) _arch=x64 ;;
    aarch64) _arch=arm64 ;;
    *) echo "unsupported architecture: ${CARCH}" >&2; return 1 ;;
  esac

  bsdtar -C "${_extractdir}" -xf "${srcdir}/ZCode-4.2.1-linux-${_arch}.deb"
  _data="$(find "${_extractdir}" -maxdepth 1 -name 'data.tar.*' -print)"
  [[ -n "${_data}" ]] || { echo 'no data.tar.* in deb' >&2; return 1; }
  bsdtar -C "${_extractdir}" -xf "${_data}"

  install -dm755 \
    "${pkgdir}/opt" \
    "${pkgdir}/usr/bin" \
    "${pkgdir}/usr/share/applications" \
    "${pkgdir}/usr/share/icons/hicolor"

  # Lowercase prefix keeps the path, command and desktop file name aligned.
  # Electron bakes the X11 WM_CLASS as "zcode" and ignores --class there, so
  # StartupWMClass stays "zcode"; --class only sets the Wayland app_id.
  cp -a "${_extractdir}/opt/ZCode" "${pkgdir}/opt/zcode"

  # Pin the OAuth login source to global Z.ai. The three upstream login
  # sources live in the host bundle, so the asar is rebuilt with only the
  # global Z.ai factory left in the provider list.
  asar extract "${pkgdir}/opt/zcode/resources/app.asar" "${srcdir}/asar-${pkgname}"
  node "${srcdir}/patch.cjs" "${pkgdir}/opt/zcode" intl "${srcdir}/asar-${pkgname}"
  rm -rf "${pkgdir}/opt/zcode/resources/app.asar.unpacked"
  asar pack "${srcdir}/asar-${pkgname}" "${pkgdir}/opt/zcode/resources/app.asar" --unpack '*.node'
  rm -rf "${srcdir}/asar-${pkgname}"

  # Upstream ships the AppArmor profile with the Debian path baked in; point
  # it at this package's prefix. The profile itself is installed by the
  # .install hook, which mirrors Debian's postinst.
  sed -i 's|/opt/ZCode|/opt/zcode|g' \
    "${pkgdir}/opt/zcode/resources/apparmor-profile"

  # Install confirmed offline artwork without adding another badge.
  for _size in 16 22 24 32 48 64 128 256 512 1024; do
    install -Dm644 "${srcdir}/zcode-${_size}.png" \
      "${pkgdir}/usr/share/icons/hicolor/${_size}x${_size}/apps/zcode.png"
  done

  install -Dm644 "${_extractdir}/usr/share/applications/zcode.desktop" \
    "${pkgdir}/usr/share/applications/zcode-intl.desktop"
  sed -i \
    -e 's|^Exec=.*|Exec=/usr/bin/zcode %U|' \
    -e 's|^Icon=.*|Icon=zcode|' \
    -e 's|^StartupWMClass=.*|StartupWMClass=zcode|' \
    "${pkgdir}/usr/share/applications/zcode-intl.desktop"

  install -Dm755 "${srcdir}/${pkgname}.sh" "${pkgdir}/usr/bin/zcode"
  chmod 4755 "${pkgdir}/opt/zcode/chrome-sandbox"

  install -Dm644 "${pkgdir}/opt/zcode/LICENSE.electron.txt" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.electron.txt"
  install -Dm644 "${pkgdir}/opt/zcode/LICENSES.chromium.html" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSES.chromium.html"

  if [[ -f "${_extractdir}/usr/share/doc/zcode/changelog.gz" ]]; then
    install -Dm644 "${_extractdir}/usr/share/doc/zcode/changelog.gz" \
      "${pkgdir}/usr/share/doc/${pkgname}/changelog.gz"
  fi

  rm -rf "${_extractdir}"
}
