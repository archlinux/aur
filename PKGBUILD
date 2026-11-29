# Maintainer: rcdfrd <rcdfrd@gmail.com>
#
# 开源版 ZCode：从 zai-org/ZCode 源码构建命令行 TUI 与 Web 工作台。
# 与 AUR 上基于官方 Linux 二进制的 zcode / z-code-bin / zcode-bin 等包不同，
# 本包只使用上游 Apache-2.0 源码，产物为 `zcode` 命令（无参数进入 TUI，`--web` 启动 Web）。

pkgname=zcode-cli
pkgver=4.0.0
pkgrel=1
pkgdesc="ZCode open-source AI coding workbench (TUI + Web) built from source"
arch=('x86_64' 'aarch64')
url="https://github.com/zai-org/ZCode"
license=('Apache-2.0')
# 发行包本身是 JS，运行仍需 Node.js；上游 mise.toml 固定 Node 24，已在 24/26 上验证。
depends=('nodejs')
makedepends=('pnpm')
optdepends=('gnome-keyring: Secret Service credential storage for Web mode')
# 提供同名命令，与安装 /usr/bin/zcode 的桌面端包互斥。
conflicts=('zcode' 'zcode-bin' 'z-code-bin' 'zcode-desktop-bin' 'zcode-ce-bin' 'zcode-pro' 'zcode-redminote11tech')
options=('!strip' '!debug')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('f9ca39a51b0b3181f979f466280123cdb3e964c0f3ed0676ede9e39e0db48d5b')

# build:zcode 生成的 install.sh 只用于自更新索引，这里填入上游 release 地址作为占位。
_dist_base_url="${url}/releases/download/v${pkgver}/"

prepare() {
  cd "ZCode-${pkgver}"

  # Web 服务直接导入 keyring，需要把它和原生绑定放入发行包的顶层 node_modules。
  sed -i '/^  "node-forge",$/a\  "@napi-rs/keyring",' scripts/zcode-distribution/assets.mjs
}

build() {
  cd "ZCode-${pkgver}"

  # 避免 husky 在非 git 目录里执行 prepare 钩子。
  export HUSKY=0
  export CI=1
  # node-gyp 默认把 Node 头文件解到 /tmp；构建机 /tmp 常为 tmpfs，空间不足会直接失败。
  export TMPDIR="${srcdir}/tmp"
  mkdir -p "${TMPDIR}"

  # 发行所需的 node-pty / sharp / koffi 等原生依赖都由上游预编译包提供，
  # 不需要在本机重新编译；跳过 install script 也能避免拉取 Electron 运行时。
  pnpm install --frozen-lockfile --ignore-scripts

  # 根 packages/shared 没有 build script，但 TUI runtime 收集阶段要求它的 dist 产物；
  # 上游 build:zcode 不会自行编译它，缺这一步会在 stageTuiRuntime 直接失败。
  # （v4.0.0 核实：packages/shared 仍无 build script，cli 对它的 workspace 依赖仍在。）
  pnpm exec tsc -b packages/shared

  pnpm --filter "@zcode/cli..." build
  pnpm --filter "@zcode/server..." build
  pnpm --filter "@zcode/web..." build

  pnpm build:zcode --skip-build --base-url "${_dist_base_url}" --out-dir dist/zcode
}

check() {
  cd "ZCode-${pkgver}"

  local _check_dir="${srcdir}/zcode-check"
  rm -rf "${_check_dir}"
  mkdir -p "${_check_dir}"
  tar -xzf "dist/zcode/releases/${pkgver}/zcode-${pkgver}.tar.gz" -C "${_check_dir}"

  node "${_check_dir}/zcode/bin/zcode.mjs" --version
  node "${_check_dir}/zcode/bin/zcode.mjs" --web --help
  (
    cd "${_check_dir}/zcode"
    node -e 'require("@napi-rs/keyring")'
  )
}

package() {
  cd "ZCode-${pkgver}"

  local _stage_dir="${srcdir}/zcode-stage"
  rm -rf "${_stage_dir}"
  mkdir -p "${_stage_dir}"
  tar -xzf "dist/zcode/releases/${pkgver}/zcode-${pkgver}.tar.gz" -C "${_stage_dir}"

  install -dm755 "${pkgdir}/usr/lib" "${pkgdir}/usr/bin"
  # --no-preserve=ownership：包内文件统一 root 属主（namcap 对 cp -a 保留构建用户
  # 属主会逐文件报 E；安装时 pacman 本就强制 root，此处仅为消除包内脏属主）。
  cp -a --no-preserve=ownership "${_stage_dir}/zcode" "${pkgdir}/usr/lib/zcode"

  # Node 26 默认启用的 node:ffi 缺少 OpenTUI 使用的 usize 类型。
  # 关闭它可让 OpenTUI 回退到发行包自带的 koffi 后端。
  cat > "${pkgdir}/usr/bin/zcode" <<'EOF'
#!/bin/sh
if node --no-experimental-ffi --version >/dev/null 2>&1; then
  exec node --no-experimental-ffi /usr/lib/zcode/bin/zcode.mjs "$@"
fi
exec node /usr/lib/zcode/bin/zcode.mjs "$@"
EOF
  chmod 755 "${pkgdir}/usr/bin/zcode"
  ln -s zcode "${pkgdir}/usr/bin/zcode-cli"

  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 NOTICE.md "${pkgdir}/usr/share/licenses/${pkgname}/NOTICE.md"
  install -Dm644 THIRD-PARTY-NOTICES.md \
    "${pkgdir}/usr/share/licenses/${pkgname}/THIRD-PARTY-NOTICES.md"
}
