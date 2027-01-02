# Maintainer: mensylisir <710080675@qq.com>
#
# 官方 Linux 压缩包重打包（GitHub release 的 zed-linux-<arch>.tar.gz，稳定通道）。
#
# 为什么不直接用 AUR 的 zed-bin：那边把载荷摊在 /usr/lib/zed 与 /usr/bin 上，
# 并声明 conflicts=(zed zed-preview-bin)，于是稳定版和预览版互斥、装一个就得卸另一个。
# 这里把载荷收进 /opt/zed，命令 /usr/bin/zed 只是一个包装脚本，和
# zed-linux-preview-bin 零路径重叠，可以两个通道同时装。
#
# 归档里的相对结构必须保住：CLI（bin/zed）按 current_exe() 的
# ../libexec/zed-editor 找编辑器主体，两者的 RPATH 都是 $ORIGIN/../lib，
# 所以 bin/、libexec/、lib/ 三者不能拆开，也不能改成符号链接。

pkgname=zed-linux-bin
pkgver=1.33.0
pkgrel=1
pkgdesc='High-performance multiplayer code editor (official Linux tarball, stable channel)'
arch=('x86_64' 'aarch64')
url='https://zed.dev'
license=('GPL-3.0-or-later' 'AGPL-3.0-or-later' 'Apache-2.0')
depends=(
  'alsa-lib'
  'gcc-libs'
  'glib2'
  'glibc'
  'libx11'
  'libxcb'
  'libxkbcommon'
  'libxkbcommon-x11'
  'vulkan-driver'
  'vulkan-icd-loader'
  'wayland'
  'zlib'
)
optdepends=(
  'openbsd-netcat: SSH remote development support'
  'clang: improved C/C++ language support'
  'cmake: building C/C++ projects'
  'gopls: improved Go language support'
  'pyright: improved Python language support'
  'rust-analyzer: improved Rust language support'
  'typescript-language-server: improved TypeScript/JavaScript support'
  'org.freedesktop.secrets: keep you logged into your Zed account'
)
provides=('zed')
# 只针对真正会抢 /usr/bin/zed 与 /usr/lib/zed 的实现；本仓库的预览包不提供
# zed，也不装这些路径，因此两者可以共存。
conflicts=('zed' 'zed-bin' 'zed-git' 'zed-preview-bin')
options=('!strip' '!debug')

source_x86_64=("zed-linux-x86_64-${pkgver}.tar.gz::https://github.com/zed-industries/zed/releases/download/v${pkgver}/zed-linux-x86_64.tar.gz")
source_aarch64=("zed-linux-aarch64-${pkgver}.tar.gz::https://github.com/zed-industries/zed/releases/download/v${pkgver}/zed-linux-aarch64.tar.gz")
sha256sums_x86_64=('6faf1458d6b77315b9db8d1e5d2ce8d38bf0b0ed31b70d546abc040760da3eba')
sha256sums_aarch64=('c5070589df922cdad12f247d2da66229a79baf648961171fcf6bd4e5b463158f')

build() {
  # CLI 的版本号输出里带着它解析到的编辑器主体路径，正好用来验证
  # bin/ ↔ libexec/ 的相对布局。这一步放在 build()：package() 在 fakeroot
  # 下带着 LD_PRELOAD=libfakeroot，跑 Rust 二进制不可靠。
  local _stage="${srcdir}/stage"
  rm -rf "${_stage}"
  install -dm755 "${_stage}"
  cp -a "${srcdir}/zed.app/bin" "${srcdir}/zed.app/libexec" \
    "${srcdir}/zed.app/lib" "${_stage}/"

  if ! readelf -d "${_stage}/bin/zed" | grep -q 'Library rpath: \[\$ORIGIN/\.\./lib\]'; then
    echo 'error: bin/zed 丢了 $ORIGIN/../lib 的 RPATH' >&2
    return 1
  fi

  local _ver
  _ver="$("${_stage}/bin/zed" --version)"
  if [[ "${_ver}" != "Zed ${pkgver} "* ]]; then
    echo "error: CLI 版本不符，实际输出：${_ver}" >&2
    return 1
  fi
  if [[ "${_ver}" != *"${_stage}/libexec/zed-editor" ]]; then
    echo "error: CLI 没有解析到包内编辑器主体：${_ver}" >&2
    return 1
  fi
}

package() {
  local _app="${srcdir}/zed.app"
  local _stage="${srcdir}/stage"

  install -dm755 "${pkgdir}/opt/zed" "${pkgdir}/usr/bin"

  # bin/ + libexec/ + lib/ 的相对布局是 CLI 与主体的硬要求，整目录照搬。
  cp -a "${_stage}/." "${pkgdir}/opt/zed/"
  install -Dm644 "${_app}/licenses.md" \
    "${pkgdir}/usr/share/licenses/${pkgname}/licenses.md"

  # 包装脚本：auto_update 看到 ZED_UPDATE_EXPLANATION 就不再自更新，
  # 升级只走 pacman。
  install -Dm755 /dev/stdin "${pkgdir}/usr/bin/zed" <<'LAUNCHER'
#!/bin/sh
export ZED_UPDATE_EXPLANATION='Zed 由 pacman 管理（zed-linux-bin），请用 yay -Syu 升级'
exec /opt/zed/bin/zed "$@"
LAUNCHER

  # desktop：只把 Exec/TryExec 指向我们的启动器，图标继续用 zed（hicolor）。
  local _desktop="${_app}/share/applications/dev.zed.Zed.desktop"
  install -Dm644 "${_desktop}" \
    "${pkgdir}/usr/share/applications/dev.zed.Zed.desktop"
  sed -i 's|^Exec=zed |Exec=/usr/bin/zed |; s|^TryExec=zed$|TryExec=/usr/bin/zed|' \
    "${pkgdir}/usr/share/applications/dev.zed.Zed.desktop"
  sed -i 's|^Exec=zed --new |Exec=/usr/bin/zed --new |' \
    "${pkgdir}/usr/share/applications/dev.zed.Zed.desktop"

  for _size in 512 1024; do
    install -Dm644 "${_app}/share/icons/hicolor/${_size}x${_size}/apps/zed.png" \
      "${pkgdir}/usr/share/icons/hicolor/${_size}x${_size}/apps/zed.png"
  done

  if ! grep -q '^Exec=/usr/bin/zed %U$' \
    "${pkgdir}/usr/share/applications/dev.zed.Zed.desktop"; then
    echo 'error: desktop 的 Exec 未指向 /usr/bin/zed' >&2
    return 1
  fi
}
