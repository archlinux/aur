# Maintainer: lzsnyy <710080675@qq.com>
#
# Upstream only ships install.sh, which downloads the Linux runtime tarball
# from the release channel and unpacks qoderwake + the bundled qodercli into
# ~/.qoderwake. This package installs that same archive system-wide.
#
# The resources/ directory must stay next to the qoderwake executable: the
# daemon reads it from the install directory and mirrors it into
# ~/.qoderwake/runtime-resources on first start.
#
# The daemon also creates ".runtime-install.lock" and runtime metadata next to
# that executable on every start, so the install directory has to be writable
# by the user running it. /usr/lib is not, hence the wrapper below stages a
# private copy of the executable and runs it from the user's data directory.
#
# The runtime archive carries no LICENSE/COPYING text, so the package declares
# LicenseRef-custom and cannot install a license file; terms are those of the
# QoderWake service (https://qoder.com/).

pkgname=qoderwake-bin
_upstreamver=1.3.4
pkgver=1.3.4
pkgrel=2
pkgdesc="QoderWake local CLI and daemon (official prebuilt Linux runtime)"
arch=('x86_64' 'aarch64')
url='https://qoder.com/'
license=('LicenseRef-custom')
depends=('glibc' 'python')
optdepends=('xdg-utils: open the QoderWake console in the default browser')
options=('!strip' '!debug')
provides=("${pkgname%-bin}=${_upstreamver}")
conflicts=("${pkgname%-bin}")

source=(
  'qoderwake-16.png'
  'qoderwake-22.png'
  'qoderwake-24.png'
  'qoderwake-32.png'
  'qoderwake-48.png'
  'qoderwake-64.png'
  'qoderwake-128.png'
  'qoderwake-256.png'
  'qoderwake-512.png'
)
sha256sums=(
  '4dfe7d60ca420701234754ae6755c2ebafe16a675767b6bf2f507bee23304a37'
  'd9fe3094eb5098ff822b616424648e822a94698982fdcfaa4071db53aeb646bb'
  'bf433df30238d9b47ae04461b09f1114c23bf61b89cb7e4269dbf29bcfc2b683'
  '2e7510085130ef1b222fd5eb999d1717dcafc910389056316bb0bf78988d7eeb'
  '0a99086ed8daa29628fbe4a7489465ac3ea2253f843e8ff2b210624f907b2250'
  '8f2443094cfe49582ae45e2211b5f3e260aa33837c936aef58f6d52e44d21adf'
  '7f788475030555736e46f2557fea98dab052e2a678e3cac2e4c9909e9d57f71e'
  'dccadee9348504fe5714c5eb79f20c79d8164828197d35a16e6f7314a22e0328'
  '90960a23f77a42b507e289d388a32fe67535724f1cc3b3d60322b478c03f3124'
)

source_x86_64=(
  "qoderwake-${_upstreamver}-linux-amd64.tar.gz::https://download.qoder.com/qoderwake/releases/${_upstreamver}/qoderwake_${_upstreamver}_linux_amd64.tar.gz"
)
source_aarch64=(
  "qoderwake-${_upstreamver}-linux-arm64.tar.gz::https://download.qoder.com/qoderwake/releases/${_upstreamver}/qoderwake_${_upstreamver}_linux_arm64.tar.gz"
)
sha256sums_x86_64=('fb63067c2d8f7664c07d960a324abd3196a0f9e24badbef7cb2e28448b284ef8')
sha256sums_aarch64=('68a64c0891921f0251f2246bd908c5dc70514b4ff3e3df323f43dd3e341ed25f')

# 区域不是由登录账号决定，而是二进制内的构建期常量：上游把区域占位符替换成
# global/cn，再由它选择域名表（qoder.com / qoder.com.cn）、homeDir 和 binaryName。
# 这里在构建时断言国际版确实固定为 global，上游若改动这段逻辑直接失败，避免两版
# 静默落到同一个区域。区域值在 Bun 打包的 JS 里，仅做只读校验，不改二进制。
check() {
  local _bin="${srcdir}/qoderwake" _sel
  _sel="$(grep -aoE 'return`[a-z]+`\?\.trim\(\)\.toLowerCase\(\)===`cn`\?`cn`:`global`' "${_bin}" | head -1)"
  if [ "${_sel}" != 'return`global`?.trim().toLowerCase()===`cn`?`cn`:`global`' ]; then
    echo "error: qoderwake region selector is not pinned to global: ${_sel:-<none>}" >&2
    return 1
  fi
}

prepare() {
  check
}

package() {
  # The tarball has no top-level directory, so makepkg extracts it flat into
  # $srcdir.
  install -dm755 "${pkgdir}/usr/lib/qoderwake/qodercli"
  install -m755 "${srcdir}/qoderwake" "${pkgdir}/usr/lib/qoderwake/qoderwake"
  install -m755 "${srcdir}/qodercli/qodercli-wake" \
    "${pkgdir}/usr/lib/qoderwake/qodercli/qodercli-wake"
  cp -a "${srcdir}/resources" "${pkgdir}/usr/lib/qoderwake/"
  find "${pkgdir}/usr/lib/qoderwake" -type d -name __pycache__ -prune -exec rm -rf {} +

  install -dm755 "${pkgdir}/usr/bin"
  ln -s ../lib/qoderwake/qodercli/qodercli-wake "${pkgdir}/usr/bin/qodercli-wake"

  # The daemon creates ".runtime-install.lock" and runtime metadata next to its
  # own executable on every start. /usr/lib is root-owned, so running the
  # packaged binary directly fails with EACCES: the daemon never comes up and
  # the desktop launcher silently does nothing. Stage a writable copy of the
  # executable in the user's data dir first; resources/ and qodercli/ are
  # linked back into the package and stay read-only.
  install -Dm755 /dev/stdin "${pkgdir}/usr/bin/qoderwake" <<'WRAPPER'
#!/bin/sh
set -u
_src='/usr/lib/qoderwake'
_ver='@RUNTIMEVER@'
_root="${XDG_DATA_HOME:-${HOME}/.local/share}/qoderwake"
_runtime="${_root}/runtime"

if [ ! -f "${_runtime}/.version" ] \
  || [ "$(cat "${_runtime}/.version" 2>/dev/null)" != "${_ver}" ]; then
  mkdir -p "${_root}" || exit 1
  _tmp="${_root}/runtime.new.$$"
  rm -rf "${_tmp}"
  mkdir -p "${_tmp}" || exit 1
  install -m755 "${_src}/qoderwake" "${_tmp}/qoderwake" || exit 1
  ln -s "${_src}/resources" "${_tmp}/resources"
  ln -s "${_src}/qodercli" "${_tmp}/qodercli"
  printf '%s\n' "${_ver}" > "${_tmp}/.version" || exit 1
  rm -rf "${_runtime}"
  mv "${_tmp}" "${_runtime}" || exit 1
fi

exec "${_runtime}/qoderwake" "$@"
WRAPPER
  sed -i "s|@RUNTIMEVER@|${_upstreamver}|" "${pkgdir}/usr/bin/qoderwake"

  # Install confirmed offline artwork without adding another badge.
  for _size in 16 22 24 32 48 64 128 256 512; do
    install -Dm644 "${srcdir}/qoderwake-${_size}.png" \
      "${pkgdir}/usr/share/icons/hicolor/${_size}x${_size}/apps/qoderwake.png"
  done

  install -Dm755 /dev/stdin "${pkgdir}/usr/lib/qoderwake/qoderwake-console" <<'CONSOLE'
#!/bin/sh
# Desktop launcher: /usr/bin/qoderwake stages the runtime in the user's data
# dir (the daemon needs a writable install directory). `start` waits for the
# daemon and is a no-op when it is already running; `portal` then always opens
# the console in the browser, whereas `start --open` only opens it on the
# first start.
/usr/bin/qoderwake start
exec /usr/bin/qoderwake portal
CONSOLE

  install -Dm644 /dev/stdin "${pkgdir}/usr/share/applications/qoderwake.desktop" <<'DESKTOP'
[Desktop Entry]
Type=Application
Name=QoderWake
Comment=Open the local QoderWake console
Exec=/usr/lib/qoderwake/qoderwake-console
Icon=qoderwake
Terminal=false
Categories=Development;
DESKTOP
}
