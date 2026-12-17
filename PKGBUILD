# Maintainer: lzsnyy <710080675@qq.com>
#
# Z.ai China edition, built from the same official ZCode Linux deb as
# zcode-cn-bin (BigModel) and zcode-intl-bin (Z.ai global). Upstream ships all
# three login sources in one binary and lets it choose at runtime; this package
# pins the OAuth provider list to Z.ai (CN) only.
# UI language follows the system locale.
#
# Installs under /opt/zcode-zai-cn with its own desktop file, icon, command and
# user data directory, so all editions can run at the same time.
#
# The canonical "zcode.desktop" id is owned by zcode-cn-bin; this package
# registers "zcode-zai-cn.desktop" to avoid clashing with it.
#
# zcode:// is baked into the app and shared by all editions; whichever package
# registers last owns the handler.
#
# conflicts also covers z-code-bin, whose /usr/share/applications/zcode.desktop
# and /usr/bin/zcode would otherwise clash with the packaged entry.

pkgname=zcode-zai-cn-bin
pkgver=4.2.1_11467
pkgrel=2
pkgdesc='ZCode — agentic development environment for GLM (official Linux build, Z.ai China login only)'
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
conflicts=('zcode-zai-cn' 'z-code-bin' 'zcode-bin' 'zcode-desktop-bin')
provides=('zcode-zai-cn')
options=('!strip')
source=(
  "${pkgname}.sh"
  'patch.cjs'
  'zcode-zai-cn-16.png'
  'zcode-zai-cn-22.png'
  'zcode-zai-cn-24.png'
  'zcode-zai-cn-32.png'
  'zcode-zai-cn-48.png'
  'zcode-zai-cn-64.png'
  'zcode-zai-cn-128.png'
  'zcode-zai-cn-256.png'
  'zcode-zai-cn-512.png'
  'zcode-zai-cn-1024.png'
)
source_x86_64=("ZCode-4.2.1-linux-x64.deb::https://cdn-zcode.z.ai/zcode/electron/releases/4.2.1/linux-x64/ZCode-4.2.1-linux-x64.deb")
source_aarch64=("ZCode-4.2.1-linux-arm64.deb::https://cdn-zcode.z.ai/zcode/electron/releases/4.2.1/linux-arm64/ZCode-4.2.1-linux-arm64.deb")
noextract=('ZCode-4.2.1-linux-x64.deb' 'ZCode-4.2.1-linux-arm64.deb')
sha256sums=(
  'ec3663a6c8ad530eb144f56c1ecbe5a51afc48d9adf5aa021ef37247f7682f96'
  'fce42a4e7a25700b43c8c4407ce3a205458dbe5f9c52f6de38c07b0c65579b43'
  '9c69623d68f8ad1bc056853b5c7a6fcceffca97b0a470c8002a218ad4de6cec6'
  '22e1c4ac19b9b8868cc94d0c0a9cffcd90eb5accd47f6b0ee52fa5b852d4e283'
  'ffeae814c67347d75b9d4e615452e94c22851bf4decb2eaf487907225828a7ca'
  'e8d15449e983b432431d273fb4ec29842d0b2b4230e99e2f6d0b894485991976'
  'e1dfda2b4b42eeb8da57d031f4ca8c231cedeec3301510833b842386db8c5795'
  '18b5abd547d3ce059b9b3d373a1f328ade42c87f86f6ca7e1d9b2e303a1fc2a3'
  '50923a3602b9adeeb88f7f454a17543ba2e73a4a1504273ef8d4d98556db54d7'
  '680bc61144502cbd383a4c9e8dcf530ca73628f3ce4f6f6ba4958d99f30eca5c'
  'bab0e544e8f179b189c3080729a01849eb5730f078e1ba3441e2a32dad64a80b'
  'ef2c8ae695f4f5f6f2b7fca08bbb4d257c088ce88361949da972b8a0bc7beb56'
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

  _app="${pkgdir}/opt/zcode-zai-cn"
  cp -a "${_extractdir}/opt/ZCode" "${_app}"

  # Pin the OAuth login source to Z.ai (China). The three upstream login
  # sources (BigModel, Z.ai CN, Z.ai global) live in the host bundle, so the
  # asar is rebuilt with only the Z.ai CN factory left in the provider list.
  asar extract "${_app}/resources/app.asar" "${srcdir}/asar-${pkgname}"
  node "${srcdir}/patch.cjs" "${_app}" zai-cn "${srcdir}/asar-${pkgname}"
  rm -rf "${_app}/resources/app.asar.unpacked"
  asar pack "${srcdir}/asar-${pkgname}" "${_app}/resources/app.asar" --unpack '*.node'
  rm -rf "${srcdir}/asar-${pkgname}"

  # Rewrite the upstream AppArmor profile (Debian paths and profile name) for
  # this package's prefix; the .install hook loads it.
  sed -i \
    -e 's|/opt/ZCode|/opt/zcode-zai-cn|g' \
    -e 's|profile "zcode"|profile "zcode-zai-cn"|' \
    -e 's|<local/zcode>|<local/zcode-zai-cn>|' \
    "${_app}/resources/apparmor-profile"

  # Install confirmed offline artwork without adding another badge.
  for _size in 16 22 24 32 48 64 128 256 512 1024; do
    install -Dm644 "${srcdir}/zcode-zai-cn-${_size}.png" \
      "${pkgdir}/usr/share/icons/hicolor/${_size}x${_size}/apps/zcode-zai-cn.png"
  done

  install -Dm644 "${_extractdir}/usr/share/applications/zcode.desktop" \
    "${pkgdir}/usr/share/applications/zcode-zai-cn.desktop"
  sed -i \
    -e 's|^Name=.*|Name=ZCode（Z.ai 中国版）|' \
    -e 's|^Exec=.*|Exec=/usr/bin/zcode-zai-cn %U|' \
    -e 's|^Icon=.*|Icon=zcode-zai-cn|' \
    -e 's|^StartupWMClass=.*|StartupWMClass=zcode|' \
    "${pkgdir}/usr/share/applications/zcode-zai-cn.desktop"

  install -Dm755 "${srcdir}/${pkgname}.sh" "${pkgdir}/usr/bin/zcode-zai-cn"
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
