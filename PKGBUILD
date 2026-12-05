# Maintainer: Akira-Amatsume <akira.uestc at gmail dot com>
# Contributor: yjun <jerrysteve1101 at gmail dot com>

pkgname="stm32cubeclt"
_pkgname="STM32CubeCLT"
pkgver=1.23.0
pkgrel=1
pkgdesc="A toolset for third-party integrated development environment (IDE) providers, allowing the use \
of STMicroelectronics proprietary tools within their own IDE frameworks. - CLT for STM32"
arch=('x86_64')
url="https://www.st.com/en/development-tools/stm32cubeclt.html"
license=('LicenseRef-SLA0048')
# libusb 1.0.12 or higher is required by STM32CubeProgrammer and ST-LINK_gdbserver.
# stlink provides ST-LINK udev rules.
depends=('stlink'
         'libusb'
         'stlink-server')
backup=('etc/profile.d/cubeclt-bin-path.sh')
options=('!strip' '!debug' 'staticlibs')
install="${pkgname}.install"

_prefix="29912"
_date="20261112"
_suffix="1839"
_pkg_name="${pkgname}_${pkgver}"
_pkg_license_name="SLA0048_${_pkgname}.txt"
_pkg_sh_name="${_pkg_name}_${_prefix}_${_date}_${_suffix}-Lin-x86_64.sh"
_pkg_tar_name="${_pkg_name}_${_prefix}_${_date}_${_suffix}-Lin.tar.gz"
_pkg_zip_name="${_pkg_name}-Lin-x86_64.sh.zip"

_manual_dl_cmd='
file="${1##*/}";
url="$2";
echo "";
echo "==> Package file not found: ${file}";
echo "==> Download page: ${url}";
echo "==> Log in, download ${file} (Part Number: STM32CubeCLT-Lnx), and save it to:";
echo "    ${PWD}";
if [ -t 0 ]; then
  if [ -n "${DISPLAY:-${WAYLAND_DISPLAY:-}}" ]; then
    if command -v xdg-open >/dev/null 2>&1; then
      xdg-open "${url}" </dev/null &>/dev/null &
      echo "==> Browser opened: ${url}";
    fi;
    if command -v notify-send >/dev/null 2>&1; then
      notify-send -i "web-browser" "STM32CubeCLT" "Log in to st.com, download ${file} and save it to ${PWD}" </dev/null &>/dev/null || true;
    fi;
  fi;
  printf "%s" "==> Press Enter once the file is saved...";
  read -r _ || exit 1;
  if [ ! -f "${PWD}/${file}" ]; then
    echo "==> File still not found: ${PWD}/${file}";
    exit 1;
  fi;
else
  exit 1;
fi'
_manual_dl_cmd="${_manual_dl_cmd//$'\n'/ }"
_manual_dl_cmd="${_manual_dl_cmd//\\/\\\\}"
_manual_dl_cmd="${_manual_dl_cmd// /\\ }"
DLAGENTS+=("manual::/usr/bin/bash -c ${_manual_dl_cmd} _ %u ${url}")
unset _manual_dl_cmd

source=("manual://${_pkg_zip_name}")
sha256sums=('d5489250a33adc921e86474c4e5286c20489001a960697dbd7092e5800eb14c5')

_bundle_sh_extract() {
  local bundle_sh="$1"
  local target="$2"

  chmod u+x "${bundle_sh}"
  rm -rf "${target}"
  "./${bundle_sh}" --noexec --target "${target}"
}

_create_profile_script() {
  local profile="$1"
  local pkg_root_dir="/opt/${pkgname}"

  local cubeprog_bindir="${pkg_root_dir}/STM32CubeProgrammer/bin"
  local stlinkgdb_bindir="${pkg_root_dir}/STLink-gdb-server/bin"
  local gnu_bindir="${pkg_root_dir}/GNU-tools-for-STM32/bin"
  local cmake_bindir="${pkg_root_dir}/CMake/bin"
  local make_bindir="${pkg_root_dir}/Make/bin"
  local ninja_bindir="${pkg_root_dir}/Ninja/bin"
  local clang_root="${pkg_root_dir}/st-arm-clang"
  local clang_bindir="${clang_root}/bin"
  local metadata_dir="${pkg_root_dir}"

  echo "Installing shell profile $(basename "${profile}")..."
  install -Dm644 /dev/stdin "${profile}" << END
# Set OVERRIDE_SYSTEM_TOOLS to 1 to prioritize
# the use of tools provided by stm32cubeclt.
OVERRIDE_SYSTEM_TOOLS=0

_cubeclt_prepend_path() {
    case ":\$PATH:" in
        *:"\$1":*)
            ;;
        *)
            PATH="\$1\${PATH:+:\$PATH}"
            ;;
    esac
}

_cubeclt_append_path() {
    case ":\$PATH:" in
        *:"\$1":*)
            ;;
        *)
            PATH="\${PATH:+\$PATH:}\$1"
            ;;
    esac
}

if [ "\${OVERRIDE_SYSTEM_TOOLS:-0}" -ge 1 ]; then
  _cubeclt_prepend_path "$gnu_bindir"
  _cubeclt_prepend_path "$clang_bindir"
  _cubeclt_prepend_path "$ninja_bindir"
  _cubeclt_prepend_path "$make_bindir"
  _cubeclt_prepend_path "$cmake_bindir"
  _cubeclt_prepend_path "$stlinkgdb_bindir"
  _cubeclt_prepend_path "$cubeprog_bindir"
  _cubeclt_prepend_path "$metadata_dir"
else
  _cubeclt_append_path "$metadata_dir"
  _cubeclt_append_path "$cubeprog_bindir"
  _cubeclt_append_path "$stlinkgdb_bindir"
  _cubeclt_append_path "$cmake_bindir"
  _cubeclt_append_path "$make_bindir"
  _cubeclt_append_path "$ninja_bindir"
  _cubeclt_append_path "$clang_bindir"
  _cubeclt_append_path "$gnu_bindir"
fi

unset OVERRIDE_SYSTEM_TOOLS
unset -f _cubeclt_prepend_path _cubeclt_append_path

export PATH
export CLANG_GCC_CMSIS_COMPILER="$clang_root"
export GCC_TOOLCHAIN_ROOT="$gnu_bindir"
END
}

_install_license() {
  local license_source="${srcdir}/${_pkg_name}/prompt_linux_license.sh"
  local license_target="${pkgdir}/usr/share/licenses/${pkgname}/${_pkg_license_name}"

  echo "Installing license ${_pkg_license_name}..."
  grep -q '^SLA0048 Rev' "${license_source}"
  awk '
    /^cat << EOF$/ { copying = 1; next }
    copying && /^EOF$/ { exit }
    copying { sub(/\r$/, ""); print }
  ' "${license_source}" | install -Dm644 /dev/stdin "${license_target}"
  test -s "${license_target}"
}

prepare() {
  cd "${srcdir}"

  _bundle_sh_extract "${_pkg_sh_name}" "${_pkg_name}"
}

package() {
  cd "${srcdir}/${_pkg_name}"

  local version
  version="$(<version.txt)"

  echo "Installing ${_pkgname} ${version}..."
  install -dm755 "${pkgdir}/opt/${pkgname}"
  tar --no-same-owner --no-same-permissions -xf "${_pkg_tar_name}" -C "${pkgdir}/opt/${pkgname}"

  _create_profile_script "${pkgdir}/etc/profile.d/cubeclt-bin-path.sh"
  _install_license
}
# vim: set sw=2 ts=2 et:
