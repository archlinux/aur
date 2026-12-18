# Maintainer: lzsnyy <710080675@qq.com>
#
# Domestic BigModel edition, built from the same official ZCode Linux deb as
# zcode-zai-cn-bin (Z.ai CN) and zcode-intl-bin (Z.ai global). Upstream ships
# all three login sources in one binary and lets it choose at runtime; this
# package pins the OAuth provider list to BigModel / 智谱 only.
# UI language follows the system locale.
#
# Installs under /opt/zcode-cn with its own desktop file, icon, command and
# user data directory, so both editions can run at the same time.
#
# This package owns the canonical "zcode.desktop" id on purpose: the app looks
# for a system-level entry with that name and, when it is missing, writes its
# own ~/.local/share/applications/zcode.desktop that launches the raw binary
# with none of this package's ZCODE_* environment, which would give the
# domestic edition a second profile outside the isolated data root. The
# international package registers "zcode-intl.desktop" instead.
#
# zcode:// is baked into the app and shared by both editions; whichever
# package registers last owns the handler (this one when both are installed).
#
# conflicts also covers z-code-bin, whose /usr/share/applications/zcode.desktop
# and /usr/bin/zcode would otherwise clash with the packaged entry.

pkgname=zcode-cn-bin
pkgver=4.2.1_11467
pkgrel=2
pkgdesc='ZCode — agentic development environment for GLM (official Linux build, BigModel login only)'
arch=('x86_64' 'aarch64')
url='https://zcode.z.ai/cn'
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
conflicts=('zcode-cn' 'z-code-bin' 'zcode-bin' 'zcode-desktop-bin')
provides=('zcode-cn')
options=('!strip')
source=(
  "${pkgname}.sh"
  'patch.cjs'
  'zcode-cn-16.png'
  'zcode-cn-22.png'
  'zcode-cn-24.png'
  'zcode-cn-32.png'
  'zcode-cn-48.png'
  'zcode-cn-64.png'
  'zcode-cn-128.png'
  'zcode-cn-256.png'
  'zcode-cn-512.png'
  'zcode-cn-1024.png'
)
source_x86_64=("ZCode-4.2.1-linux-x64.deb::https://cdn-zcode.z.ai/zcode/electron/releases/4.2.1/linux-x64/ZCode-4.2.1-linux-x64.deb")
source_aarch64=("ZCode-4.2.1-linux-arm64.deb::https://cdn-zcode.z.ai/zcode/electron/releases/4.2.1/linux-arm64/ZCode-4.2.1-linux-arm64.deb")
noextract=('ZCode-4.2.1-linux-x64.deb' 'ZCode-4.2.1-linux-arm64.deb')
sha256sums=(
  '87499d60c8de436735c7f8ce192909ff1bb4b891275ef485f37fc1b4b1df37e2'
  'fce42a4e7a25700b43c8c4407ce3a205458dbe5f9c52f6de38c07b0c65579b43'
  'f377a575891a7f2537bc4497aa9a68578b07e259b3998a6542e2e1fd15a2cdf1'
  '7cd063ebc8453c12242bdd564879a1ecfad9b085c002b249bb77b000ba941d10'
  'b9b89c8c489f7b2414a169ec1bce8144d64c2d92667b88227c41e3ee6d64145e'
  'e971b0adffc53a450dcd77ffab4f09f896cc6d08bea6eb4d1b7f0333ded474ce'
  '413f7fef7666efb1e93683ef8f1d2bd97a667ae1165df2b9cc47023c604d6a35'
  '4386de8169a68a65ebf48897047ea6dae545b895685aa7475bf0f001515693db'
  '821418aa08bf1dbf3670606ad81251e08d8a5a7c08d5b96fe8d9f45f48b81653'
  '0fc7e2dd7a140b678acdc8d503883d9d257a40af5c1f102504c223615f29a1d0'
  'e643b667f05e419faacaf47d4adfd231aa7c4e5bea512defaa3933a56cd8ac5a'
  '1c3f7b228c57a4c91fb99eb5fb572af7feb5f21f0723232fd0be3098ee97e8d1'
)
sha256sums_x86_64=('0459ab8d321affa6df302b283997637c097a343a17ff8de9bdd8d0081e5fb087')
sha256sums_aarch64=('6038ff0b7a92e846fe5b6b81c9f4f4fd87a2d92de59e184691d9739fd88832a4')

package() {
  local _extractdir _data _size _arch _app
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

  _app="${pkgdir}/opt/zcode-cn"
  cp -a "${_extractdir}/opt/ZCode" "${_app}"

  # Pin the OAuth login source to BigModel (China). The three upstream login
  # sources (BigModel, Z.ai CN, Z.ai global) live in the host bundle, so the
  # asar is rebuilt with only the BigModel factory left in the provider list.
  asar extract "${_app}/resources/app.asar" "${srcdir}/asar-${pkgname}"
  node "${srcdir}/patch.cjs" "${_app}" bigmodel "${srcdir}/asar-${pkgname}"
  rm -rf "${_app}/resources/app.asar.unpacked"
  asar pack "${srcdir}/asar-${pkgname}" "${_app}/resources/app.asar" --unpack '*.node'
  rm -rf "${srcdir}/asar-${pkgname}"

  # Rewrite the upstream AppArmor profile (Debian paths and profile name) for
  # this package's prefix; the .install hook loads it.
  sed -i \
    -e 's|/opt/ZCode|/opt/zcode-cn|g' \
    -e 's|profile "zcode"|profile "zcode-cn"|' \
    -e 's|<local/zcode>|<local/zcode-cn>|' \
    "${_app}/resources/apparmor-profile"

  # Install confirmed offline artwork without adding another badge.
  for _size in 16 22 24 32 48 64 128 256 512 1024; do
    install -Dm644 "${srcdir}/zcode-cn-${_size}.png" \
      "${pkgdir}/usr/share/icons/hicolor/${_size}x${_size}/apps/zcode-cn.png"
  done

  install -Dm644 "${_extractdir}/usr/share/applications/zcode.desktop" \
    "${pkgdir}/usr/share/applications/zcode.desktop"
  sed -i \
    -e 's|^Name=.*|Name=ZCode（BigModel 国内版）|' \
    -e 's|^Exec=.*|Exec=/usr/bin/zcode-cn %U|' \
    -e 's|^Icon=.*|Icon=zcode-cn|' \
    -e 's|^StartupWMClass=.*|StartupWMClass=zcode|' \
    "${pkgdir}/usr/share/applications/zcode.desktop"

  install -Dm755 "${srcdir}/${pkgname}.sh" "${pkgdir}/usr/bin/zcode-cn"
  chmod 4755 "${_app}/chrome-sandbox"

  install -Dm644 "${_app}/LICENSE.electron.txt" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.electron.txt"
  install -Dm644 "${_app}/LICENSES.chromium.html" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSES.chromium.html"

  if [[ -f "${_extractdir}/usr/share/doc/zcode/changelog.gz" ]]; then
    install -Dm644 "${_extractdir}/usr/share/doc/zcode/changelog.gz" \
      "${pkgdir}/usr/share/doc/${pkgname}/changelog.gz"
  fi

  rm -rf "${_extractdir}"
}
