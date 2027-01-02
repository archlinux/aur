# Maintainer: mensylisir <710080675@qq.com>
#
# 官方 Linux 压缩包的预览通道重打包（GitHub release 的 v<ver>-pre 标签）。
#
# 与 zed-linux-bin 并列设计：载荷进 /opt/zed-preview，命令 /usr/bin/zed-preview，
# 图标与 desktop 各用各的名字，因此两包可以同时安装（AUR 上的 zed-bin 与
# zed-preview-bin 是互斥的，冲突声明加 /usr/lib/zed 的路径重叠）。
#
# 上游预览包的 CLI 仍叫 `zed`、主体在 libexec/zed-editor，desktop 是
# dev.zed.Zed-Preview.desktop：CLI 按 ../libexec/zed-editor 找主体，RPATH 是
# ../lib，所以 bin/、libexec/、lib/ 必须保持同一相对布局。
#
# 注意：两个通道共用 ~/.config/zed 与 ~/.local/share/zed（上游行为），
# 同时开两个实例有会话数据库争用风险；预览版跑过库迁移后，稳定版可能读不了。

pkgname=zed-linux-preview-bin
pkgver=1.34.0
pkgrel=1
pkgdesc='High-performance multiplayer code editor (official Linux tarball, preview channel)'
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
# 不提供 zed：否则会和 zed-linux-bin 的 conflicts=(zed) 相互排斥。
# 只和 AUR 的预览包互斥（它会占用同一个 dev.zed.Zed-Preview.desktop）。
conflicts=('zed-preview-bin')
options=('!strip' '!debug')

_tag="v${pkgver}-pre"
source_x86_64=("zed-linux-preview-x86_64-${pkgver}.tar.gz::https://github.com/zed-industries/zed/releases/download/${_tag}/zed-linux-x86_64.tar.gz")
source_aarch64=("zed-linux-preview-aarch64-${pkgver}.tar.gz::https://github.com/zed-industries/zed/releases/download/${_tag}/zed-linux-aarch64.tar.gz")
sha256sums_x86_64=('06471b36e99f35e4bd8d84f73b05b08f1ecaa0b2a5a49b15dd4456d0f75c8cec')
sha256sums_aarch64=('4d22aa53e27db22abb1a486c017b4166d63d453206a1c1ba72b9305fc511a34b')

build() {
  # 版本串形如 "Zed preview 1.34.0 <hash> – <解析到的编辑器主体>"，正好同时
  # 验证版本与 bin/ ↔ libexec/ 的相对布局。放在 build() 是因为 package()
  # 在 fakeroot 下带 LD_PRELOAD=libfakeroot，跑 Rust 二进制不可靠。
  local _stage="${srcdir}/stage"
  rm -rf "${_stage}"
  install -dm755 "${_stage}"
  cp -a "${srcdir}/zed-preview.app/bin" "${srcdir}/zed-preview.app/libexec" \
    "${srcdir}/zed-preview.app/lib" "${_stage}/"

  if ! readelf -d "${_stage}/bin/zed" | grep -q 'Library rpath: \[\$ORIGIN/\.\./lib\]'; then
    echo 'error: bin/zed 丢了 $ORIGIN/../lib 的 RPATH' >&2
    return 1
  fi

  local _ver
  _ver="$("${_stage}/bin/zed" --version)"
  if [[ "${_ver}" != "Zed preview ${pkgver} "* ]]; then
    echo "error: CLI 版本不符，实际输出：${_ver}" >&2
    return 1
  fi
  if [[ "${_ver}" != *"${_stage}/libexec/zed-editor" ]]; then
    echo "error: CLI 没有解析到包内编辑器主体：${_ver}" >&2
    return 1
  fi
}

package() {
  local _app="${srcdir}/zed-preview.app"
  local _stage="${srcdir}/stage"

  install -dm755 "${pkgdir}/opt/zed-preview" "${pkgdir}/usr/bin"

  cp -a "${_stage}/." "${pkgdir}/opt/zed-preview/"
  install -Dm644 "${_app}/licenses.md" \
    "${pkgdir}/usr/share/licenses/${pkgname}/licenses.md"

  install -Dm755 /dev/stdin "${pkgdir}/usr/bin/zed-preview" <<'LAUNCHER'
#!/bin/sh
export ZED_UPDATE_EXPLANATION='Zed Preview 由 pacman 管理（zed-linux-preview-bin），请用 yay -Syu 升级'
exec /opt/zed-preview/bin/zed "$@"
LAUNCHER

  # desktop 保留上游的 dev.zed.Zed-Preview 名字：应用 id 与 desktop 文件名
  # 要对得上，任务栏/图标才能正确归组。只改 Exec/TryExec/Icon。
  local _desktop="${_app}/share/applications/dev.zed.Zed-Preview.desktop"
  install -Dm644 "${_desktop}" \
    "${pkgdir}/usr/share/applications/dev.zed.Zed-Preview.desktop"
  sed -i 's|^Exec=zed |Exec=/usr/bin/zed-preview |; s|^Exec=zed --new |Exec=/usr/bin/zed-preview --new |; s|^TryExec=zed$|TryExec=/usr/bin/zed-preview|; s|^Icon=zed$|Icon=zed-preview|' \
    "${pkgdir}/usr/share/applications/dev.zed.Zed-Preview.desktop"

  # 图标改名，避免与稳定版的 hicolor/…/zed.png 撞路径。
  for _size in 512 1024; do
    install -Dm644 "${_app}/share/icons/hicolor/${_size}x${_size}/apps/zed.png" \
      "${pkgdir}/usr/share/icons/hicolor/${_size}x${_size}/apps/zed-preview.png"
  done

  if ! grep -q '^Exec=/usr/bin/zed-preview %U$' \
    "${pkgdir}/usr/share/applications/dev.zed.Zed-Preview.desktop"; then
    echo 'error: desktop 的 Exec 未指向 /usr/bin/zed-preview' >&2
    return 1
  fi
}
