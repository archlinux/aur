# Maintainer: lzsnyy <710080675@qq.com>
#
# Repack of the official Linux build of 百智办公 / MonkeyAI, the team AI
# workspace published by Chaitin. Upstream ships a real Electron build for
# Linux (x86_64 and aarch64) with its own runtime binaries (monkeyai-runtime,
# ohmyagent, monkeyai-node, office-preview-server), so nothing is ported from
# another platform and no helper runs under Wine.
#
# Download source: the desktop page (https://work.baizhi.cloud/) and the
# download endpoint it links (release.monkeycode-ai.com, an Aliyun OSS bucket)
# both point at the same build, and the app's own electron-updater feed
# (resources/app-update.yml) uses that host as well, so it is the official
# release location. Versioned files are served next to the latest aliases and
# are used here; pkgver is the deb control "Version", cross-checked against
# latest-linux.yml (asserted in prepare()).
#
# The deb installs to /opt with a postinst that registers /usr/bin/monkeyai,
# sets the sandbox helper and loads its AppArmor profile; those steps are
# reproduced here.

pkgname=monkeyai-bin
pkgver=26.1127.2
pkgrel=1
_appdir='MonkeyAI'
pkgdesc='Team AI workspace desktop client (百智办公 / MonkeyAI, official Linux build)'
arch=('x86_64' 'aarch64')
url='https://work.baizhi.cloud/'
license=('LicenseRef-Proprietary')
# Mirrors the deb's Depends, minus the libraries no shipped ELF actually needs
# (libXss, libXtst, libuuid) and plus alsa-lib, which the Electron binary does
# link against but the Debian control file omits.
depends=(
  'alsa-lib'
  'at-spi2-core'
  'gtk3'
  'hicolor-icon-theme'
  'libnotify'
  'libsecret'
  'mesa'
  'nss'
  'systemd-libs'
  'xdg-utils'
)
makedepends=('imagemagick')
optdepends=('libappindicator: tray icon support')
install="${pkgname}.install"
provides=('monkeyai')
conflicts=('monkeyai')
options=('!strip')
# latest-linux.yml is the release manifest the app's own updater reads; it is a
# moving target, so its checksum (and therefore this package) must be bumped
# whenever upstream publishes a release. It pins the version for prepare().
source=("latest-linux.yml::https://release.monkeycode-ai.com/public/monkeyai/desktop/linux/x64/latest-linux.yml")
source_x86_64=("monkeyai-${pkgver}-amd64.deb::https://release.monkeycode-ai.com/public/monkeyai/desktop/linux/x64/MonkeyAI-${pkgver}-linux-amd64.deb")
source_aarch64=("monkeyai-${pkgver}-arm64.deb::https://release.monkeycode-ai.com/public/monkeyai/desktop/linux/arm64/MonkeyAI-${pkgver}-linux-arm64.deb")
noextract=("monkeyai-${pkgver}-amd64.deb"
           "monkeyai-${pkgver}-arm64.deb")
sha256sums=('fe78532fca7a6d31a774b5449139cd30047a8fc6b900182b6fc9871203cbdbe8')
sha256sums_x86_64=('59fba6f4959cc4b9b6a2bbfa0ca5a52fc2f1c6bb6598aea1ae79b9057f5e7db6')
sha256sums_aarch64=('29d16dd818702c33d10451a16e64d7b95ec09bc77c7a263aa94eb58ef666d8a8')

prepare() {
  # The versioned deb names are derived from pkgver, so a silently moved
  # download page cannot ship a package whose pkgver is older than its payload.
  grep -qx "version: ${pkgver}" "${srcdir}/latest-linux.yml" ||
    { echo "error: latest-linux.yml does not report ${pkgver}" >&2; return 1; }
  if [[ "${CARCH}" == 'x86_64' ]]; then
    grep -q "MonkeyAI-${pkgver}-linux-amd64.deb" "${srcdir}/latest-linux.yml" ||
      { echo "error: latest-linux.yml does not list the ${pkgver} deb" >&2; return 1; }
  fi
}

package() {
  local _deb _tmp _data _icon _size
  case "${CARCH}" in
    x86_64) _deb="monkeyai-${pkgver}-amd64.deb" ;;
    aarch64) _deb="monkeyai-${pkgver}-arm64.deb" ;;
  esac

  # Keep the unpacked tree inside srcdir: the deb plus its payload peak at
  # ~1.4 GiB and /tmp is a tmpfs on many systems.
  _tmp="${srcdir}/_pkgroot"
  rm -rf "${_tmp}"
  mkdir -p "${_tmp}"
  # Upstream's data archive carries Chinese-named skill references. makepkg
  # builds with a C locale, where bsdtar cannot convert those names and drops
  # every non-ASCII path, so extract under a UTF-8 locale explicitly.
  LC_ALL=C.UTF-8 bsdtar -C "${_tmp}" -xf "${srcdir}/${_deb}"
  _data="$(find "${_tmp}" -maxdepth 1 -name 'data.tar.*' -print)"
  [ -n "${_data}" ] && [ "$(printf '%s\n' "${_data}" | wc -l)" -eq 1 ] ||
    { echo "error: unexpected deb layout: ${_data}" >&2; return 1; }
  LC_ALL=C.UTF-8 bsdtar -C "${_tmp}" -xf "${_data}"

  install -dm755 \
    "${pkgdir}/opt" \
    "${pkgdir}/usr/bin" \
    "${pkgdir}/usr/share/applications" \
    "${pkgdir}/usr/share/icons/hicolor"

  cp -a "${_tmp}/opt/${_appdir}" "${pkgdir}/opt/"

  # The deb's postinst symlinks this; ship the link itself so no script is
  # needed, and keep the binary name the desktop entry and app id expect.
  ln -s "/opt/${_appdir}/monkeyai" "${pkgdir}/usr/bin/monkeyai"

  # Keep upstream's desktop file name: it is what app.asar declares as
  # "desktopName" and what Wayland uses as the application id.
  install -Dm644 "${_tmp}/usr/share/applications/monkeyai.desktop" \
    "${pkgdir}/usr/share/applications/monkeyai.desktop"
  sed -i \
    -e 's|^Exec=.*|Exec=/usr/bin/monkeyai %U|' \
    -e 's|^Icon=.*|Icon=monkeyai|' \
    "${pkgdir}/usr/share/applications/monkeyai.desktop"

  # Upstream ships one 256x256 PNG plus a 1024x1024 copy in resources; derive
  # the standard hicolor sizes from the large one so every launcher finds an
  # icon instead of falling back to a missing-image placeholder.
  _icon="${pkgdir}/opt/${_appdir}/resources/icon.png"
  for _size in 512 256 128 64 48 32 24 16; do
    install -Dm644 /dev/null \
      "${pkgdir}/usr/share/icons/hicolor/${_size}x${_size}/apps/monkeyai.png"
    magick "${_icon}" -resize "${_size}x${_size}" \
      "${pkgdir}/usr/share/icons/hicolor/${_size}x${_size}/apps/monkeyai.png"
  done

  # The install hook raises this to setuid only where user namespaces are
  # unavailable; keep the packaged mode at 0755 like the deb itself.
  chmod 0755 "${pkgdir}/opt/${_appdir}/chrome-sandbox"

  # Upstream's own Chromium licence report stays in /opt; keep only the small
  # Electron notice in the licence directory instead of copying 20 MB.
  install -Dm644 "${pkgdir}/opt/${_appdir}/LICENSE.electron.txt" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.electron.txt"

  if [[ -f "${_tmp}/usr/share/doc/monkeyai/changelog.gz" ]]; then
    install -Dm644 "${_tmp}/usr/share/doc/monkeyai/changelog.gz" \
      "${pkgdir}/usr/share/doc/${pkgname}/changelog.gz"
  fi

  rm -rf "${_tmp}"
}
