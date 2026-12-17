# Maintainer: lzsnyy <710080675@qq.com>
#
# Domestic edition of qoderwake. Upstream only ships install.sh, which
# downloads the Linux runtime tarball from the release channel and unpacks
# qoderwake-cn + the bundled qodercli-cn into ~/.qoderwake-cn. This package
# installs that same archive system-wide.
#
# The resources/ directory must stay next to the qoderwake-cn executable: the
# daemon reads it from the install directory and mirrors it into
# ~/.qoderwake-cn/runtime-resources on first start. It can coexist with the
# international package: different binary names, state dirs and ports.
#
# The daemon also creates ".runtime-install.lock" and runtime metadata next to
# that executable on every start, so the install directory has to be writable
# by the user running it. /usr/lib is not, hence the wrapper below stages a
# private copy of the executable and runs it from the user's data directory.
#
# The runtime archive carries no LICENSE/COPYING text, so the package declares
# LicenseRef-custom and cannot install a license file; terms are those of the
# QoderWake service (https://qoder.cn/).

pkgname=qoderwake-cn-bin
_upstreamver=1.3.4-cn
pkgver=1.3.4_cn
pkgrel=2
pkgdesc="QoderWake 国内版 local CLI and daemon (official prebuilt Linux runtime)"
arch=('x86_64' 'aarch64')
url='https://qoder.cn/'
license=('LicenseRef-custom')
depends=('glibc' 'python')
optdepends=('xdg-utils: open the QoderWake console in the default browser')
options=('!strip' '!debug')
provides=("${pkgname%-bin}=${pkgver}")
conflicts=("${pkgname%-bin}")

source=(
  'qoderwake-cn-16.png'
  'qoderwake-cn-22.png'
  'qoderwake-cn-24.png'
  'qoderwake-cn-32.png'
  'qoderwake-cn-48.png'
  'qoderwake-cn-64.png'
  'qoderwake-cn-128.png'
  'qoderwake-cn-256.png'
  'qoderwake-cn-512.png'
)
sha256sums=(
  '636c1f8fff821455c625aab6b670f7c839fdbf5d852d5628e36e6840cbbf7faf'
  'a69a09dd0acb26ff7c5b27fee5fc2fd6ea097db677c8cb04a6002ef592feedda'
  '5e670fafabd2183dea44a6527aff3db7ddaf110ed5bacd734a582be4142ac22a'
  '4b17593f32e6cce1c1332ce5f5b44f88c0eaa551484b33b8e18c1bdec80b31da'
  'f9526dfb32c2789b36fa4168bbfecbcf513e96e06ace309b30234d8b7b935f0b'
  '24bfbf270386802d64aa773c45f8cd44d539972806319d20847b31b815df7feb'
  'fc4b2a49b3e667e6b15de722468cb08b83f47afc346e74c3bd8e468d6d4d50b3'
  '7f52fd75636876ff0ed203d6d4259eaa4740585e97297bdee2a0676818af156c'
  '4964215522fa967de61e776ffa94c6a12afb86506fae0ddcec648602bc62229a'
)

source_x86_64=(
  "qoderwake-cn-${_upstreamver}-linux-amd64.tar.gz::https://ide.qoder.com.cn/qoderwake-cn/releases/${_upstreamver}/qoderwake-cn_${_upstreamver}_linux_amd64.tar.gz"
)
source_aarch64=(
  "qoderwake-cn-${_upstreamver}-linux-arm64.tar.gz::https://ide.qoder.com.cn/qoderwake-cn/releases/${_upstreamver}/qoderwake-cn_${_upstreamver}_linux_arm64.tar.gz"
)
sha256sums_x86_64=('47a0281c55c731d3604f48172f2b9806653f709388ad0606776df33876afab3e')
sha256sums_aarch64=('0c95eb6305938da32d1acec372104aa0da476e2bfc5b6412cd18032d7a4032e8')

# 区域不是由登录账号决定，而是二进制内的构建期常量：上游把区域占位符替换成
# cn/global，再由它选择域名表（qoder.com.cn / qoder.com）、homeDir 和 binaryName。
# 这里在构建时断言国内版确实固定为 cn，上游若改动这段逻辑直接失败，避免两版
# 静默落到同一个区域。区域值在 Bun 打包的 JS 里，仅做只读校验，不改二进制。
check() {
  local _bin="${srcdir}/qoderwake-cn" _sel
  _sel="$(grep -aoE 'return`[a-z]+`\?\.trim\(\)\.toLowerCase\(\)===`cn`\?`cn`:`global`' "${_bin}" | head -1)"
  if [ "${_sel}" != 'return`cn`?.trim().toLowerCase()===`cn`?`cn`:`global`' ]; then
    echo "error: qoderwake-cn region selector is not pinned to cn: ${_sel:-<none>}" >&2
    return 1
  fi
}

prepare() {
  check
}

package() {
  # The tarball has no top-level directory, so makepkg extracts it flat into
  # $srcdir.
  install -dm755 "${pkgdir}/usr/lib/qoderwake-cn/qodercli"
  install -m755 "${srcdir}/qoderwake-cn" "${pkgdir}/usr/lib/qoderwake-cn/qoderwake-cn"
  install -m755 "${srcdir}/qodercli/qodercli-cn-wake" \
    "${pkgdir}/usr/lib/qoderwake-cn/qodercli/qodercli-cn-wake"
  cp -a "${srcdir}/resources" "${pkgdir}/usr/lib/qoderwake-cn/"
  find "${pkgdir}/usr/lib/qoderwake-cn" -type d -name __pycache__ -prune -exec rm -rf {} +

  install -dm755 "${pkgdir}/usr/bin"
  ln -s ../lib/qoderwake-cn/qodercli/qodercli-cn-wake \
    "${pkgdir}/usr/bin/qodercli-cn-wake"

  # The daemon creates ".runtime-install.lock" and runtime metadata next to its
  # own executable on every start. /usr/lib is root-owned, so running the
  # packaged binary directly fails with EACCES: the daemon never comes up and
  # the desktop launcher silently does nothing. Stage a writable copy of the
  # executable in the user's data dir first; resources/ and qodercli/ are
  # linked back into the package and stay read-only.
  install -Dm755 /dev/stdin "${pkgdir}/usr/bin/qoderwake-cn" <<'WRAPPER'
#!/bin/sh
set -u
_src='/usr/lib/qoderwake-cn'
_ver='@RUNTIMEVER@'
_root="${XDG_DATA_HOME:-${HOME}/.local/share}/qoderwake-cn"
_runtime="${_root}/runtime"

if [ ! -f "${_runtime}/.version" ] \
  || [ "$(cat "${_runtime}/.version" 2>/dev/null)" != "${_ver}" ]; then
  mkdir -p "${_root}" || exit 1
  _tmp="${_root}/runtime.new.$$"
  rm -rf "${_tmp}"
  mkdir -p "${_tmp}" || exit 1
  install -m755 "${_src}/qoderwake-cn" "${_tmp}/qoderwake-cn" || exit 1
  ln -s "${_src}/resources" "${_tmp}/resources"
  ln -s "${_src}/qodercli" "${_tmp}/qodercli"
  printf '%s\n' "${_ver}" > "${_tmp}/.version" || exit 1
  rm -rf "${_runtime}"
  mv "${_tmp}" "${_runtime}" || exit 1
fi

exec "${_runtime}/qoderwake-cn" "$@"
WRAPPER
  sed -i "s|@RUNTIMEVER@|${_upstreamver}|" "${pkgdir}/usr/bin/qoderwake-cn"

  # Install confirmed offline artwork without adding another badge.
  for _size in 16 22 24 32 48 64 128 256 512; do
    install -Dm644 "${srcdir}/qoderwake-cn-${_size}.png" \
      "${pkgdir}/usr/share/icons/hicolor/${_size}x${_size}/apps/qoderwake-cn.png"
  done

  install -Dm755 /dev/stdin "${pkgdir}/usr/lib/qoderwake-cn/qoderwake-cn-console" <<'CONSOLE'
#!/bin/sh
# Desktop launcher: /usr/bin/qoderwake-cn stages the runtime in the user's data
# dir (the daemon needs a writable install directory). `start` waits for the
# daemon and is a no-op when it is already running; `portal` then always opens
# the console in the browser, whereas `start --open` only opens it on the
# first start.
/usr/bin/qoderwake-cn start
exec /usr/bin/qoderwake-cn portal
CONSOLE

  install -Dm644 /dev/stdin "${pkgdir}/usr/share/applications/qoderwake-cn.desktop" <<'DESKTOP'
[Desktop Entry]
Type=Application
Name=QoderWake 国内版
Comment=打开 QoderWake 国内版本地控制台
Exec=/usr/lib/qoderwake-cn/qoderwake-cn-console
Icon=qoderwake-cn
Terminal=false
Categories=Development;
DESKTOP
}
