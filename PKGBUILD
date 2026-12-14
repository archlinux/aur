# Maintainer: liblaf <30631553+liblaf@users.noreply.github.com>

pkgname=faceform-wrap
pkgver=2026.12.23
pkgrel=1
# Opaque path component of the versioned download URL; updated with pkgver.
_download_id=50dd8da25c9b5d7b9f33c638acf35f7c
pkgdesc='Topology transfer tool that fits a base mesh to 3D scans'
arch=('x86_64')
url='https://faceform.com/wrap/'
license=('LicenseRef-Faceform-Wrap-EULA')
depends=(
  'alsa-lib'
  'dbus'
  'expat'
  'freetype2'
  'gdbm'
  'glib2'
  'glibc'
  'gst-plugins-base-libs'
  'gstreamer'
  'hicolor-icon-theme'
  'hwloc'
  'krb5'
  'libcap'
  'libdrm'
  'libgcc'
  'libglvnd'
  'libgomp'
  'libquadmath'
  'libstdc++'
  'orc'
  'sh'
  'sqlite'
  'systemd-libs'
  'util-linux-libs'
  'wayland'
  'xz'
  'zlib'
)
makedepends=('imagemagick' 'patchelf')
optdepends=('xdg-utils: open documentation links in a web browser')
# The vendor bundle ships its own Qt and Python; keep it as distributed.
options=('!strip' '!debug')
source=(
  "Faceform_Wrap_${pkgver}_${_download_id}_Linux.tar.xz::https://downloads.faceform.com/file/faceform/Wrap/${pkgver}/${_download_id}/Faceform_Wrap_${pkgver}_Linux.tar.xz"
  "${pkgname}-${pkgver}-${pkgrel}.ico::https://docs.faceform.com/Wrap/_static/Wrap.ico"
  "${pkgname}.desktop"
)
sha256sums=('9ef383f74ecd6ad7ed745b1b147fecef9c008cfc3d5cfba7c7a35bce95f8d7b5'
            '15ff8592cec9b6169440a428ffe0603d26dc820ea88aaee0ba77a09fd397914e'
            '9dd85365f5b960563ed2834f9b4d5393dabe266b104c95f78f5753e1c1a2f212')

prepare() {
  local bundle="Faceform_Wrap_${pkgver}_Linux"
  local file rpath entry kept rel binary
  local -a entries
  # Replace vendor build-machine library paths with $ORIGIN-relative paths to bundled libs.
  while IFS= read -r -d '' file; do
    case "${file}" in
      "${bundle}/Wrap" | "${bundle}/WrapCmd" | "${bundle}/WrapServer") continue ;;
    esac
    [[ "$(od -An -tx1 -N4 "${file}")" == ' 7f 45 4c 46' ]] || continue
    rpath=$(patchelf --print-rpath "${file}")
    [[ -n "${rpath}" ]] || continue
    kept=
    IFS=: read -r -a entries <<< "${rpath}"
    for entry in "${entries[@]}"; do
      # shellcheck disable=SC2016
      [[ "${entry}" == '$ORIGIN'* || "${entry}" == '${ORIGIN}'* ]] && kept+="${kept:+:}${entry}"
    done
    [[ "${kept}" != "${rpath}" ]] || continue
    if [[ -z "${kept}" ]]; then
      rel=$(realpath --relative-to="$(dirname "${file}")" "${bundle}/lib")
      if [[ "${rel}" == '.' ]]; then
        # shellcheck disable=SC2016
        kept='$ORIGIN'
      else
        kept="\$ORIGIN/${rel}"
      fi
    fi
    # Use DT_RPATH so executables' $ORIGIN/lib also applies to bundled libraries' dependencies.
    patchelf --force-rpath --set-rpath "${kept}" "${file}"
  done < <(find "${bundle}" -type f -print0)

  # Ensure top-level executables always use DT_RPATH even if upstream drops vendor paths.
  for binary in Wrap WrapCmd WrapServer; do
    # shellcheck disable=SC2016
    patchelf --force-rpath --set-rpath '$ORIGIN/lib' "${bundle}/${binary}"
  done
}

build() {
  local icon="${pkgname}-${pkgver}-${pkgrel}.ico[5]"
  [[ "$(magick identify -format '%wx%h' "${icon}")" == '256x256' ]]
  magick "${icon}" "${pkgname}.png"
}

package() {
  install -d "${pkgdir}/usr/lib/${pkgname}"
  cp -a --no-preserve=ownership "Faceform_Wrap_${pkgver}_Linux/." "${pkgdir}/usr/lib/${pkgname}/"
  # The bundled libwayland-client.so.0 links libffi.so.6, which upstream dropped
  # in favor of libffi.so.8; use the system wayland libraries instead.
  rm "${pkgdir}/usr/lib/${pkgname}/lib/libwayland-"{client.so.0,cursor.so.0,egl.so.1}
  chmod -R u=rwX,go=rX "${pkgdir}/usr/lib/${pkgname}"

  # Replace the vendor launchers, keeping their documented names. The embedded
  # Python needs PYTHONHOME; the binaries already find bundled libraries through
  # their $ORIGIN RPATH, so LD_LIBRARY_PATH (which leaked into child processes
  # and included the working directory) is not set.
  local binary
  for binary in Wrap WrapCmd; do
    printf '#!/bin/sh\nexport PYTHONHOME=/usr/lib/%s\nexec /usr/lib/%s/%s "$@"\n' \
      "${pkgname}" "${pkgname}" "${binary}" > "${pkgdir}/usr/lib/${pkgname}/${binary}.sh"
    chmod 755 "${pkgdir}/usr/lib/${pkgname}/${binary}.sh"
  done
  install -d "${pkgdir}/usr/bin"
  ln -s "/usr/lib/${pkgname}/Wrap.sh" "${pkgdir}/usr/bin/Wrap.sh"
  ln -s "/usr/lib/${pkgname}/WrapCmd.sh" "${pkgdir}/usr/bin/WrapCmd.sh"

  install -Dm644 "${pkgname}.desktop" -t "${pkgdir}/usr/share/applications"
  install -Dm644 "${pkgname}.png" "${pkgdir}/usr/share/icons/hicolor/256x256/apps/${pkgname}.png"
  [[ -f "${pkgdir}/usr/lib/${pkgname}/Faceform Wrap EULA.html" ]]
  install -d "${pkgdir}/usr/share/licenses/${pkgname}"
  ln -s "/usr/lib/${pkgname}/Faceform Wrap EULA.html" "${pkgdir}/usr/share/licenses/${pkgname}/EULA.html"
}
