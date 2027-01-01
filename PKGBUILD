# Maintainer: lzsnyy <710080675@qq.com>
#
# Anaconda's Kilo Desktop. Upstream publishes a single mutable "latest" deb
# per architecture (no versioned URLs, no update manifest). The control
# Version used to stay at 1.0.0 across releases; since 1.0.2 it does move
# (1.0.3 as of 2026-12-18), but a rebuild can still keep the same Version, so
# the deb's Last-Modified date stays appended to pkgver and a rebuilt artifact
# still reads as an upgrade. sha256sums pin the exact bytes that were audited,
# so an unnoticed upstream rebuild fails here instead of silently shipping.
#
# The deb bundles prebuilt Electron 45 runtime, app.asar and the unpacked
# native modules (keytar, koffi, better-sqlite3, @parcel/watcher, runtimed).
# Those are ABI-locked to this Electron build, so it is repacked rather than
# rebuilt against the distro's electron package.

pkgname=kilo-desktop-bin
_appver=1.0.4
_builddate=20261231
pkgver=${_appver}.${_builddate}
pkgrel=1
pkgdesc="Kilo Desktop by Anaconda, an AI coding agent with local notebooks and plugins"
arch=('x86_64' 'aarch64')
url='https://kilo.ai'
license=('custom')
depends=(
  'gtk3' 'nss' 'nspr' 'at-spi2-core' 'at-spi2-atk' 'cairo' 'pango'
  'glib2' 'dbus' 'libcups' 'libdrm' 'mesa' 'libx11' 'libxcb'
  'libxcomposite' 'libxdamage' 'libxext' 'libxfixes' 'libxrandr'
  'libxkbcommon' 'alsa-lib' 'systemd-libs' 'libsecret' 'expat'
)
optdepends=(
  'xdg-utils: open external links'
  'gnome-keyring: store credentials in the system keyring'
  'trash-cli: move files to the trash from the built-in file browser'
)
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!strip' '!debug')

source_x86_64=(
  "kilo-desktop-${pkgver}-x86_64.deb::https://autoupdate.desktop.anaconda.com/kilo-desktop/latest/latest/linux/x64/kilo-desktop.deb"
)
source_aarch64=(
  "kilo-desktop-${pkgver}-aarch64.deb::https://autoupdate.desktop.anaconda.com/kilo-desktop/latest/latest/linux/arm64/kilo-desktop.deb"
)
sha256sums_x86_64=('c05f46c0f546a01df52f4b4fa1de08a38ac9d8ea7a6b9fc548c803b709e310e0')
sha256sums_aarch64=('250c31752a0ab925304a403b68eee1f9c2a3ea635d5937adc83afa843a025bf8')
noextract=(
  "kilo-desktop-${pkgver}-x86_64.deb"
  "kilo-desktop-${pkgver}-aarch64.deb"
)

build() {
  local _deb
  case "${CARCH}" in
    x86_64) _deb="kilo-desktop-${pkgver}-x86_64.deb" ;;
    aarch64) _deb="kilo-desktop-${pkgver}-aarch64.deb" ;;
    *) printf 'unsupported architecture: %s\n' "${CARCH}" >&2; return 1 ;;
  esac

  rm -rf "${srcdir}/deb" "${srcdir}/payload"
  install -dm755 "${srcdir}/deb" "${srcdir}/payload"
  bsdtar -xf "${srcdir}/${_deb}" -C "${srcdir}/deb"
  bsdtar -xf "${srcdir}/deb/data.tar.xz" -C "${srcdir}/payload"

  # pkgver embeds the packaging date; upstream bumps the real version rarely.
  # If the control version moves, tell the maintainer instead of mislabelling.
  local _controlver
  _controlver="$(bsdtar -xOf "${srcdir}/deb/control.tar.xz" ./control \
    | sed -n 's/^Version: //p')"
  if [ "${_controlver}" != "${_appver}" ]; then
    echo "error: upstream version is ${_controlver}, expected ${_appver}; update _appver/_builddate/sha256sums" >&2
    return 1
  fi

  # The Electron runtime, app.asar and every unpacked native module are
  # vendored; verify the runtime we ship is the one the native code expects.
  local _electron
  _electron="$(cat "${srcdir}/payload/usr/lib/kilo-desktop/version")"
  # Electron 45.8.1 (1.0.4 起由 45.7.0 升上来)。运行时、app.asar 与解包的原生模块
  # 全部来自同一个 deb，因此都针对该运行时构建；断言保持精确，运行时被悄悄替换时
  # 直接失败而不是打包出 ABI 不匹配的 .node。
  if [ "${_electron}" != "45.8.1" ]; then
    echo "error: unexpected Electron runtime ${_electron}; re-audit native modules" >&2
    return 1
  fi
}

package() {
  install -dm755 "${pkgdir}/opt/kilo-desktop"
  cp -a "${srcdir}/payload/usr/lib/kilo-desktop/." "${pkgdir}/opt/kilo-desktop/"
  chmod 4755 "${pkgdir}/opt/kilo-desktop/chrome-sandbox"

  # CHROME_DESKTOP keeps the Wayland app_id and the X11 WM_CLASS tied to the
  # desktop file name, so the launcher and the task bar group correctly.
  install -Dm755 /dev/stdin "${pkgdir}/usr/bin/kilo-desktop" <<'LAUNCHER'
#!/bin/sh
unset ELECTRON_RUN_AS_NODE
export CHROME_DESKTOP='kilo-desktop.desktop'
exec /opt/kilo-desktop/kilo-desktop "$@"
LAUNCHER

  install -Dm644 "${srcdir}/payload/usr/share/applications/kilo-desktop.desktop" \
    "${pkgdir}/usr/share/applications/kilo-desktop.desktop"
  install -Dm644 "${srcdir}/payload/usr/share/pixmaps/kilo-desktop.png" \
    "${pkgdir}/usr/share/pixmaps/kilo-desktop.png"
  install -Dm644 "${srcdir}/payload/usr/share/pixmaps/kilo-desktop.png" \
    "${pkgdir}/usr/share/icons/hicolor/1024x1024/apps/kilo-desktop.png"
  install -Dm644 "${srcdir}/payload/usr/share/doc/kilo-desktop/copyright" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
