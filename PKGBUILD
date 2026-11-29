# Maintainer: lzsnyy <710080675@qq.com>
#
# Loomy is iFLYTEK's desktop AI assistant. The vendor site only offers Windows
# and macOS builds (its download API answers 400 for Linux), but a Debian
# package of the Linux client (UOS/Kylin style layout, `Maintainer: iflytek`)
# exists and is mirrored at the release below. The payload is a real Linux
# build: `resources/app.asar` differs from the Windows one and carries
# linux-x64 helper runtimes plus its own Electron 42.3.0, and there is not a
# single Windows binary in it, so nothing runs under Wine.
#
# Provenance caveat: the mirror is a personal GitHub repository, not a vendor
# domain, so the chain of custody cannot be verified. The package is only as
# trustworthy as that mirror; its release assets' sha256 digests are pinned
# here and match the files we repacked.
#
# Known upstream limitations, kept as-is because they are inside app.asar:
# - `/electron/main.js` calls `app.commandLine.appendSwitch("no-sandbox")`
#   unconditionally, so Chromium's sandbox never engages and this package
#   deliberately does not install a setuid chrome-sandbox.
# - the @napi-rs/keyring and @napi-rs/canvas platform packages shipped in
#   app.asar.unpacked are darwin-arm64 only (and the only Mach-O binding is
#   msgpackr-extract-darwin-arm64), so those optional features fall back or
#   fail on Linux.
# - the only bundled opencode runtime is resources/opencode/linux-x64, so
#   aarch64 is packaged but not smoke-tested and its local agent is absent.
#
# Differences from the existing loomy-bin AUR package: the bundled Electron and
# Node are kept (no system electron42/nodejs dependency), no live HTML page is
# used as a licence source, the app is flattened into /opt/loomy-app-bin, and
# no setuid helper is installed.

pkgname=loomy-app-bin
pkgver=0.9.39
pkgrel=1
_debver="${pkgver}.0"
_debname='cn.xunfei.loomy.otohime'
pkgdesc='Loomy AI desktop assistant from iFLYTEK (Linux build, repacked)'
arch=('x86_64' 'aarch64')
url='https://loomy.xunfei.cn/'
license=('LicenseRef-Proprietary')
# libsecret and libnotify are loaded with dlopen from the Electron/Node side
# rather than appearing in DT_NEEDED; python-pip and git come from the deb's
# own Depends and are used by the bundled skills.
depends=(
  'alsa-lib'
  'at-spi2-core'
  'cairo'
  'dbus'
  'expat'
  'gcc-libs'
  'git'
  'glib2'
  'gtk3'
  'hicolor-icon-theme'
  'libcups'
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
  'mesa'
  'nspr'
  'nss'
  'pango'
  'python-pip'
  'systemd-libs'
  'xdg-utils'
)
optdepends=(
  'kde-cli-tools: file deletion support (kioclient)'
  'libappindicator: tray icon support'
  'pipewire: WebRTC desktop sharing under Wayland'
  'trash-cli: move deleted files to the trash'
)
provides=("loomy=${pkgver}")
conflicts=('loomy-bin')
options=('!strip')
source_x86_64=("loomy-${pkgver}-x86_64.deb::https://github.com/kota-rina3/hokeshi/releases/download/Loomy${pkgver}/${_debname}_${_debver}_amd64.deb")
source_aarch64=("loomy-${pkgver}-aarch64.deb::https://github.com/kota-rina3/hokeshi/releases/download/Loomy${pkgver}/${_debname}_${_debver}_arm64.deb")
noextract=("loomy-${pkgver}-x86_64.deb"
           "loomy-${pkgver}-aarch64.deb")
sha256sums=()
sha256sums_x86_64=('437632c79b16bad0c7126e96e7729005eae4396ab211593340539627476c098d')
sha256sums_aarch64=('a596546aaa9a41a700d5d78d14984cda46e042cb0a00e556a1e91b517ea33ae5')

prepare() {
  local _deb _arch
  case "${CARCH}" in
    x86_64) _deb="loomy-${pkgver}-x86_64.deb"; _arch='x86-64' ;;
    aarch64) _deb="loomy-${pkgver}-aarch64.deb"; _arch='ARM aarch64' ;;
    *) echo "error: unsupported architecture ${CARCH}" >&2; return 1 ;;
  esac

  local _tmp="${srcdir}/_pkgroot"
  rm -rf "${_tmp}"
  mkdir -p "${_tmp}"
  # The payload carries Chinese-named skill files; makepkg builds under the C
  # locale, where bsdtar drops every non-ASCII path, so extract as UTF-8.
  LC_ALL=C.UTF-8 bsdtar -C "${_tmp}" -xf "${srcdir}/${_deb}"
  LC_ALL=C.UTF-8 bsdtar -C "${_tmp}" -xf "${_tmp}"/data.tar.*

  local _root="${_tmp}/opt/apps/${_debname}"
  for _f in files/loomy files/resources/app.asar files/resources/app.asar.unpacked/package.json \
            files/LICENSE entries/applications/Loomy.desktop; do
    if [[ ! -e "${_root}/${_f}" ]]; then
      echo "error: ${_f} missing; the deb layout changed" >&2
      return 1
    fi
  done

  # A dropped non-ASCII path would make the build succeed with a crippled
  # skills tree; upstream ships 6945 entries, so require essentially all.
  local _count
  _count="$(find "${_root}/files" | wc -l)"
  if (( _count < 6900 )); then
    echo "error: only ${_count} payload entries extracted (expected ~6945)" >&2
    return 1
  fi

  # Refuse a payload whose binary does not match the source package's arch
  # (a repacked x86_64 tree behind the arm64 name would otherwise ship).
  if ! file -b "${_root}/files/loomy" | grep -q "${_arch}"; then
    echo "error: files/loomy is not ${_arch}; the deb does not match ${CARCH}" >&2
    return 1
  fi

  # The Linux build's own package.json is the authoritative version; a repack
  # of an older deb under a newer pkgver would otherwise go unnoticed.
  local _appver
  _appver="$(head -n 6 "${_root}/files/resources/app.asar.unpacked/package.json" \
    | grep -oP '"version"\s*:\s*"\K[^"]+' | head -1)"
  if [[ "${_appver}" != "${pkgver}" ]]; then
    echo "error: app.asar reports ${_appver}, PKGBUILD says ${pkgver}" >&2
    return 1
  fi
}

package() {
  local _root="${srcdir}/_pkgroot/opt/apps/${_debname}"

  install -dm755 "${pkgdir}/opt/${pkgname}" "${pkgdir}/usr/bin" \
    "${pkgdir}/usr/share/applications"

  # Flatten upstream's files/ directory to /opt/<pkgname>; app.asar resolves
  # everything through process.resourcesPath and has no /opt/apps reference, so
  # the UOS wrapper directory is not needed.
  cp -a "${_root}/files/." "${pkgdir}/opt/${pkgname}/"
  ln -s "/opt/${pkgname}/loomy" "${pkgdir}/usr/bin/loomy"

  # Upstream's desktop file points at the UOS install path, passes the same
  # --no-sandbox flag the app already forces, and leaves MimeType empty even
  # though the app registers the loomy:// scheme. Rewrite those fields.
  install -Dm644 "${_root}/entries/applications/Loomy.desktop" \
    "${pkgdir}/usr/share/applications/loomy.desktop"
  sed -i \
    -e 's|^Exec=.*|Exec=/usr/bin/loomy %U|' \
    -e 's|^Icon=.*|Icon=loomy|' \
    -e 's|^StartupWMClass=.*|StartupWMClass=loomy\nMimeType=x-scheme-handler/loomy;|' \
    -e '/^MimeType=$/d' \
    -e '/^Encoding=/d' \
    "${pkgdir}/usr/share/applications/loomy.desktop"

  # Upstream ships 16-256 px icons; keep every size and its exact artwork.
  local _icon _size
  for _icon in "${_root}"/entries/icons/hicolor/*/apps/Loomy.png; do
    _size="$(basename "$(dirname "$(dirname "${_icon}")")")"
    install -Dm644 "${_icon}" \
      "${pkgdir}/usr/share/icons/hicolor/${_size}/apps/loomy.png"
  done

  # Upstream's files/LICENSE is Electron's MIT text, not Loomy's EULA (which
  # lives at https://loomy.xunfei.cn/docs/Safe/Loomy-user and is not copied
  # here because the page changes between releases).
  install -Dm644 "${_root}/files/LICENSE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.electron.txt"

  # The app forces --no-sandbox itself, so the helper is never used as a
  # setuid sandbox; keep it non-setuid on disk anyway.
  chmod 0755 "${pkgdir}/opt/${pkgname}/chrome-sandbox"

  # The scheme handler is inserted next to StartupWMClass; fail the build if a
  # future deb drops that key before the sed could add it.
  if ! grep -qx 'MimeType=x-scheme-handler/loomy;' \
    "${pkgdir}/usr/share/applications/loomy.desktop"; then
    echo "error: loomy.desktop lost its loomy:// handler" >&2
    return 1
  fi
}
