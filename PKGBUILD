# Maintainer: lzsnyy <710080675@qq.com>
#
# Loomy is iFLYTEK's desktop AI assistant. The vendor site only offers Windows
# and macOS builds (its download API answers 400 for Linux), but a Debian
# package of the Linux client (UOS/Kylin style layout, `Maintainer: iflytek`)
# exists and is mirrored at the release below. The payload is a real Linux
# build: since 2.0.0 the app lives in an unpacked `resources/app` directory
# (no app.asar) with linux-x64 native modules and its own Electron 42.3.0.
# Upstream also ships a few Windows-only helpers (pet-input.exe, opencode.exe,
# win32-x64 artifact-labeler/desktop-control assets) in the same deb; they are
# inert on Linux and kept as-is.
#
# Provenance caveat: the mirror is a personal GitHub repository, not a vendor
# domain, so the chain of custody cannot be verified. The package is only as
# trustworthy as that mirror; its release assets' sha256 digests are pinned
# here and match the files we repacked.
#
# Known upstream limitations, kept as-is because they are inside the payload:
# - 2.0.0 no longer forces `--no-sandbox`; chrome-sandbox is left non-setuid
#   exactly as the deb ships it, so Chromium's sandbox relies on unprivileged
#   user namespaces (the Arch default).
# - resources/native, resources/desktop-control, resources/artifact-labeler
#   and resources/runtimes/skill-wheels only ship win32-x64 builds, so those
#   optional helpers are absent on Linux.
# - the aarch64 deb is a complete linux-arm64 tree (linux-arm64 native
#   modules, same 2.0.0 payload) but is not smoke-tested; only its sha256 and
#   layout are verified here.
#
# Differences from the existing loomy-bin AUR package: the bundled Electron and
# Node are kept (no system electron42/nodejs dependency), no live HTML page is
# used as a licence source, the app is flattened into /opt/loomy-app-bin, and
# no setuid helper is installed.

pkgname=loomy-app-bin
pkgver=2.0.0
pkgrel=2
_debver="${pkgver}.0"
# 镜像的 release tag 并不总是 Loomy<pkgver>：2.0.0 用 Loomy2.0.0.0，
# 0.9.39 用的是 Loomy0.9.39。每次升级都要先核对 tag，否则 404。
_debtag='Loomy2.0.0.0'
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
source_x86_64=("loomy-${pkgver}-x86_64.deb::https://github.com/kota-rina3/hokeshi/releases/download/${_debtag}/${_debname}_${_debver}_amd64.deb")
source_aarch64=("loomy-${pkgver}-aarch64.deb::https://github.com/kota-rina3/hokeshi/releases/download/${_debtag}/${_debname}_${_debver}_arm64.deb")
noextract=("loomy-${pkgver}-x86_64.deb"
           "loomy-${pkgver}-aarch64.deb")
sha256sums=()
sha256sums_x86_64=('456457c3f814a4082bf6b54d509c604dfb414e6db7d5e78f47b9e8ab8ed9ecf3')
sha256sums_aarch64=('b1bb34f2076d797d66a696eb290768216c69b9d0742896c197fb44e80b33dbcc')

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
  # 2.0.0 把 app.asar 换成了 resources/app 目录，可执行文件也从 loomy 改为 Loomy。
  for _f in files/Loomy files/resources/app/package.json \
            files/LICENSE entries/applications/Loomy.desktop; do
    if [[ ! -e "${_root}/${_f}" ]]; then
      echo "error: ${_f} missing; the deb layout changed" >&2
      return 1
    fi
  done

  # A dropped non-ASCII path would make the build succeed with a crippled
  # skills tree; upstream ships ~65700 entries, so require essentially all.
  local _count
  _count="$(find "${_root}/files" | wc -l)"
  if (( _count < 65000 )); then
    echo "error: only ${_count} payload entries extracted (expected ~65700)" >&2
    return 1
  fi

  # Refuse a payload whose binary does not match the source package's arch
  # (a repacked x86_64 tree behind the arm64 name would otherwise ship).
  if ! file -b "${_root}/files/Loomy" | grep -q "${_arch}"; then
    echo "error: files/Loomy is not ${_arch}; the deb does not match ${CARCH}" >&2
    return 1
  fi

  # The Linux build's own package.json is the authoritative version; a repack
  # of an older deb under a newer pkgver would otherwise go unnoticed.
  local _appver
  _appver="$(grep -oP '"version"\s*:\s*"\K[^"]+' "${_root}/files/resources/app/package.json" | head -1)"
  if [[ "${_appver}" != "${pkgver}" ]]; then
    echo "error: payload reports ${_appver}, PKGBUILD says ${pkgver}" >&2
    return 1
  fi
}

package() {
  local _root="${srcdir}/_pkgroot/opt/apps/${_debname}"

  install -dm755 "${pkgdir}/opt/${pkgname}" "${pkgdir}/usr/bin" \
    "${pkgdir}/usr/share/applications"

  # Flatten upstream's files/ directory to /opt/<pkgname>; the payload resolves
  # its resources relative to the executable and never references /opt/apps,
  # so the UOS wrapper directory is not needed.
  cp -a "${_root}/files/." "${pkgdir}/opt/${pkgname}/"
  ln -s "/opt/${pkgname}/Loomy" "${pkgdir}/usr/bin/loomy"

  # Upstream's desktop file points at the UOS install path and leaves MimeType
  # empty even though the app registers the loomy:// scheme. Rewrite those
  # fields. StartupWMClass is kept verbatim: 2.0.0 renamed the app to
  # loomy-desktop-v2 and the window class follows the upstream package.json.
  install -Dm644 "${_root}/entries/applications/Loomy.desktop" \
    "${pkgdir}/usr/share/applications/loomy.desktop"
  sed -i \
    -e 's|^Exec=.*|Exec=/usr/bin/loomy %U|' \
    -e 's|^Icon=.*|Icon=loomy|' \
    -e '/^MimeType=/d' \
    -e '/^Encoding=/d' \
    -e 's|^StartupWMClass=.*|&\nMimeType=x-scheme-handler/loomy;|' \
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
