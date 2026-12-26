# Maintainer: Yakov Till <yakov.till@gmail.com>

pkgname=localsr-bin
pkgver=0.8.0beta
pkgrel=1
pkgdesc="Offline AI image and video upscaling, denoising and restoration desktop app"
arch=('x86_64')
url="https://localsr.com"
license=('AGPL-3.0-only')

depends=(
  'cairo'
  'dbus'
  'gdk-pixbuf2'
  'glib2'
  'glibc'
  'gtk3'
  'libayatana-appindicator'
  'libgcc'
  'libsoup3'
  'libstdc++'
  'webkit2gtk-4.1'
  'xdg-utils'
  'zlib'
)
optdepends=(
  'ffmpeg: encode exported video with the system FFmpeg'
  'intel-compute-runtime: OpenCL driver for Intel GPUs (OpenVINO)'
)
makedepends=('patchelf')
provides=('localsr')
conflicts=('localsr')
# Prebuilt payload: no debug split package is wanted. The bundled engine
# libraries ship with their symbol tables, which makepkg's strip removes
# without changing behaviour.
options=('!debug')

# Upstream tags are v<version>-beta and pkgver cannot carry a hyphen, so the
# suffix is glued to the number (1.2.3beta is 1.2.3-beta), which still sorts
# before the stable 1.2.3 under pacman's vercmp.
_upver="${pkgver/beta/-beta}"
_deb="LocalSR-v${_upver}-Linux-CPU-amd64.deb"
source=("${_deb}::https://github.com/HerRei/local-upscale/releases/download/v${_upver}/${_deb}")
sha256sums=('68678243fd273281eedfe5ce9e4dc34b6d3c1aaf97a6543c3745569280e81d78')

latestver() {
  gh api repos/HerRei/local-upscale/releases/latest --jq '.tag_name' |
    sed -nE 's/^v//; s/-beta$/beta/; /^[0-9]+(\.[0-9]+)*[A-Za-z0-9._]*$/p'
}

prepare() {
  rm -rf "${srcdir}/root"
  mkdir -p "${srcdir}/root"
  bsdtar -O -xf "${srcdir}/${_deb}" 'data.tar.*' | bsdtar -xf - -C "${srcdir}/root"

  # Upstream's Linux build leaves its CI Python prefix in the runtime search path
  # of the frozen engine modules: /opt/hostedtoolcache/Python/... as DT_RUNPATH and
  # a conda prefix as DT_RPATH on torchvision. That path exists on no user machine,
  # and each module's NEEDED entries resolve either to a system library or to a
  # library shipped in this tree, so the search path is recomputed per file from
  # where those entries actually live.
  local _engine="${srcdir}/root/usr/lib/LocalSR/engine/_internal" _elf _needed _dir _entry _search
  while IFS= read -r -d '' _elf; do
    _search=$(patchelf --print-rpath "${_elf}")
    [[ -n ${_search} && ${_search} != *'$ORIGIN'* ]] || continue
    _search=
    for _needed in $(patchelf --print-needed "${_elf}"); do
      _dir=$(find "${_engine}" -name "${_needed}" -print -quit)
      [[ -n ${_dir} ]] || continue
      _entry=$(realpath --relative-to="$(dirname "${_elf}")" "$(dirname "${_dir}")")
      if [[ ${_entry} == . ]]; then
        _entry='$ORIGIN'
      else
        _entry="\$ORIGIN/${_entry}"
      fi
      [[ ":${_search}:" == *":${_entry}:"* ]] || _search="${_search:+${_search}:}${_entry}"
    done
    if [[ -n ${_search} ]]; then
      patchelf --set-rpath "${_search}" "${_elf}"
    else
      patchelf --remove-rpath "${_elf}"
    fi
  done < <(find "${srcdir}/root/usr/lib/LocalSR" -type f \( -name '*.so' -o -name '*.so.*' \) -print0)
}

check() {
  local _home="${srcdir}/home" _report
  mkdir -p "${_home}"
  # The host's own headless smoke test starts the bundled engine and completes a
  # protocol handshake with it; HOME and the XDG paths are kept out of the build
  # user's account.
  _report=$(env -i HOME="${_home}" PATH=/usr/bin:/bin \
    "${srcdir}/root/usr/bin/localsr-next" --headless-smoke-test) || {
    printf 'LocalSR smoke test failed:\n%s\n' "${_report}" >&2
    return 1
  }
  grep -q '"passed": true' <<<"${_report}" || {
    printf 'LocalSR smoke test reported no pass:\n%s\n' "${_report}" >&2
    return 1
  }
}

package() {
  cp -a "${srcdir}/root/." "${pkgdir}/"

  # Upstream ships the licence text inside /usr/lib/LocalSR; Arch expects the
  # declared licence payload under /usr/share/licenses.
  install -Dm644 "${pkgdir}/usr/lib/LocalSR/LICENSE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "${pkgdir}/usr/lib/LocalSR/LICENSE-EXCEPTIONS" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-EXCEPTIONS"
}
