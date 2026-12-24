# Maintainer: mensylisir <710080675@qq.com>
#
# Repack of the official Linux AppImage (electron-builder 26, Electron 44.9.2).
# The AUR already has kettu-bin, which swaps in the distro's electron44 and
# strips foreign-arch files; this package instead keeps the bundled runtime.
# The AppImage's Linux native modules (node-pty, agent-device, serve-sim) are
# built against exactly this Electron revision, and its helper programs
# (kettu-browser-host, kettu-mcp-bridge, cua-driver) are looked up next to it
# in resources/, so the whole squashfs tree is installed under /usr/lib.
#
# Kettu spawns `node` from PATH to run package-based agents and MCP servers
# and tells the user to install Node.js when it is missing, hence nodejs is a
# hard dependency. Its self-updater only replaces AppImages (it checks
# $APPIMAGE and reports updates as unsupported otherwise), so launching the
# extracted binary leaves pacman as the update path.

pkgname=kettu-appimage-bin
pkgver=0.1.106
pkgrel=1
pkgdesc='Desktop workbench for terminal coding agents, side by side (official Linux AppImage)'
arch=('x86_64' 'aarch64')
url='https://www.kettu.sh/'
license=('AGPL-3.0-only')
install="${pkgname}.install"
depends=(
  'alsa-lib'
  'at-spi2-core'
  'cairo'
  'dbus'
  'expat'
  'gcc-libs'
  'glib2'
  'glibc'
  'gtk3'
  'hicolor-icon-theme'
  'libcups'
  'libdrm'
  'libnotify'
  'libsecret'
  'libx11'
  'libxcb'
  'libxcomposite'
  'libxdamage'
  'libxext'
  'libxfixes'
  'libxkbcommon'
  'libxrandr'
  'libxrender'
  'libxss'
  'libxtst'
  'mesa'
  'nodejs'
  'nspr'
  'nss'
  'pango'
  'systemd-libs'
  'util-linux-libs'
  'xdg-utils'
)
optdepends=(
  'libappindicator-gtk3: tray icon support'
  'python: run Python-based MCP servers and skill scripts'
  'python-gobject: desktop automation (computer use) on GNOME'
  'github-cli: agent flows that drive gh'
  'pipewire: WebRTC desktop sharing under Wayland'
)
provides=("kettu=${pkgver}")
conflicts=('kettu')
options=('!strip' '!debug')
source_x86_64=("kettu-${pkgver}-x86_64.AppImage::https://github.com/KettuAI/Kettu/releases/download/v${pkgver}/Kettu-x86_64.AppImage")
source_aarch64=("kettu-${pkgver}-aarch64.AppImage::https://github.com/KettuAI/Kettu/releases/download/v${pkgver}/Kettu-arm64.AppImage")
noextract=("kettu-${pkgver}-x86_64.AppImage"
           "kettu-${pkgver}-aarch64.AppImage")
sha256sums=()
sha256sums_x86_64=('2d9afa659a5e6e6afd121c7cb127e508cd31dbc527f0e20db31e7aa1336d938f')
sha256sums_aarch64=('e0a1ad60718fbfed3ec5fb6b6c335f7daa34b502d43e4bf27db1fca3923d1cf2')

prepare() {
  local _img _arch _version

  case "${CARCH}" in
    x86_64) _arch='x86-64' ;;
    aarch64) _arch='ARM aarch64' ;;
    *) echo "error: unsupported architecture ${CARCH}" >&2; return 1 ;;
  esac

  _img="${srcdir}/kettu-${pkgver}-${CARCH}.AppImage"
  rm -rf "${srcdir}/squashfs-root"
  chmod +x "${_img}"
  if ! ( cd "${srcdir}" && "${_img}" --appimage-extract >/dev/null ); then
    echo "error: AppImage extraction failed" >&2
    return 1
  fi

  local _appdir="${srcdir}/squashfs-root"
  for _f in kettu kettu.desktop resources/app.asar; do
    if [[ ! -e "${_appdir}/${_f}" ]]; then
      echo "error: extracted AppImage lacks ${_f}" >&2
      return 1
    fi
  done

  # Refuse an AppImage whose runtime does not match the source package's arch
  # (the arm64 asset behind the x86_64 name would otherwise ship).
  if ! file -b "${_appdir}/kettu" | grep -q "${_arch}"; then
    echo "error: kettu binary is not ${_arch}; the AppImage does not match ${CARCH}" >&2
    return 1
  fi

  # The AppImage's desktop entry is electron-builder's authoritative version.
  _version="$(sed -n 's/^X-AppImage-Version=//p' "${_appdir}/kettu.desktop" | head -n1)"
  if [[ "${_version}" != "${pkgver}" ]]; then
    echo "error: AppImage version ${_version:-<none>} does not match pkgver ${pkgver}" >&2
    return 1
  fi
  # app.asar is an uncompressed container, so its package.json is greppable.
  if ! grep -aq '"name": "kettu"' "${_appdir}/resources/app.asar" ||
    ! grep -aq "\"version\": \"${pkgver}\"" "${_appdir}/resources/app.asar"; then
    echo "error: app.asar does not report kettu ${pkgver}" >&2
    return 1
  fi

  # The squashfs carries directories as 0700 (including the root), so a normal
  # user cannot traverse /usr/lib/kettu at all. GLib then refuses to load the
  # desktop entry because its Exec target is not executable, and GNOME never
  # lists the app. Normalize the whole tree, keeping existing exec bits.
  chmod -R a+rX "${_appdir}"

  # AppRun only exists to mount the image and to add --no-sandbox because a
  # setuid helper cannot work from the FUSE mount; this package installs the
  # helper with the setuid bit instead, so launch the binary directly.
  sed -i \
    -e 's|^Exec=.*|Exec=/usr/bin/kettu %U|' \
    "${_appdir}/kettu.desktop"
  if ! grep -qx 'Exec=/usr/bin/kettu %U' "${_appdir}/kettu.desktop"; then
    echo "error: failed to rewrite kettu.desktop Exec" >&2
    return 1
  fi
}

package() {
  local _appdir="${srcdir}/squashfs-root"

  install -dm755 "${pkgdir}/usr/lib/kettu" "${pkgdir}/usr/bin" \
    "${pkgdir}/usr/share/applications"
  cp -a "${_appdir}/." "${pkgdir}/usr/lib/kettu/"
  # Keep the install root traversable even if cp -a restored upstream's mode.
  chmod 755 "${pkgdir}/usr/lib/kettu"
  rm -f "${pkgdir}/usr/lib/kettu/AppRun" "${pkgdir}/usr/lib/kettu/.DirIcon"

  ln -s /usr/lib/kettu/kettu "${pkgdir}/usr/bin/kettu"

  # Chromium's setuid sandbox helper; unprivileged user namespaces are the
  # fallback when the filesystem is mounted nosuid.
  chmod 4755 "${pkgdir}/usr/lib/kettu/chrome-sandbox"

  install -Dm644 "${_appdir}/kettu.desktop" \
    "${pkgdir}/usr/share/applications/kettu.desktop"

  local _icon _size
  for _icon in "${_appdir}"/usr/share/icons/hicolor/*/apps/kettu.png; do
    _size="$(basename "$(dirname "$(dirname "${_icon}")")")"
    install -Dm644 "${_icon}" \
      "${pkgdir}/usr/share/icons/hicolor/${_size}/apps/kettu.png"
  done

  # The repository is AGPL-3.0, but the AppImage carries only Electron's and
  # Chromium's texts plus the bundled dependencies' notices.
  install -Dm644 "${_appdir}/LICENSE.electron.txt" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.electron.txt"
  install -Dm644 "${_appdir}/LICENSES.chromium.html" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSES.chromium.html"
  install -Dm644 "${_appdir}/resources/third-party-notices.txt" \
    "${pkgdir}/usr/share/licenses/${pkgname}/third-party-notices.txt"

  # The window class comes from the upstream desktopName (kettu.desktop).
  if ! grep -qx 'StartupWMClass=kettu' \
    "${pkgdir}/usr/share/applications/kettu.desktop"; then
    echo "error: kettu.desktop lost StartupWMClass=kettu" >&2
    return 1
  fi
}
