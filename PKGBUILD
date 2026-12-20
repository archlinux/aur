# Maintainer: mensylisir <710080675@qq.com>
#
# Facade Framework 的官方 Linux 构建重打包（MIT）。
#
# 上游把同一个仓库拆成两条发布线：`extension/<ver>` 是 VS Code 扩展
# （.vsix，各平台各一份），`framework/<ver>` 才是能在 Linux 上直接跑的
# 命令行框架。这里打包 framework 线：`facade`（启动/管理 agent、
# 收发消息、跨机器 mesh）与 `facade-mcp`（把 agent 控制能力以 MCP
# 暴露给其它应用）。
#
# 两个二进制都是 static-pie 链接（`file` 显示 "static-pie linked"），
# 因此不依赖系统 glibc/openssl 版本；agent 本体（claude、codex 等 CLI）
# 由用户自行安装，从 PATH 调用，故不写死 depends。
#
# 上游 install.sh 会把程序装到 ~/.local/share/facade 并改 PATH；这里装到
# /usr/bin，交给 pacman 管理。`facade upgrade` 仍会往用户目录自更新，README
# 里已提示用 pacman 升级。

pkgname=facadecode-bin
pkgver=0.1.1
pkgrel=2
pkgdesc='High-performance agent collaboration framework: CLI plus MCP server for running and coordinating coding agents'
arch=('x86_64' 'aarch64')
url='https://github.com/y5ez3g/facadecode'
license=('MIT')
checkdepends=('file')
options=('!strip' '!debug')
optdepends=(
  'openssh: Agent Mesh 通过 SSH 连接多台机器'
  'claude-code: 由 facade 启动的 Claude Code agent'
  'codex-cli: 由 facade 启动的 Codex agent'
)
source_x86_64=("facade-framework-${pkgver}-linux-x64.tar.gz::${url}/releases/download/framework/${pkgver}/facade-framework-linux-x64.tar.gz")
source_aarch64=("facade-framework-${pkgver}-linux-arm64.tar.gz::${url}/releases/download/framework/${pkgver}/facade-framework-linux-arm64.tar.gz")
# 两个架构的 sha256 与 release 附件 SHA256SUMS 中对应行一致。
sha256sums_x86_64=('ce66361cdbed8d240c579d19ff93cdf25fc6b37313c8c669eb88f48ba55994e5')
sha256sums_aarch64=('7dc629fe865c44b414ebe04feca7a25179f65991355c920ac7c3f6b1b2dd51c8')

prepare() {
  local _version
  _version=$(<"${srcdir}/VERSION")
  # 发布包内的 VERSION 带构建串（0.1.1+framework.<ts>.<sha>），前缀必须等于 pkgver，
  # 否则说明 tag 与产物不一致，构建失败而不是产出错版本。
  if [[ "${_version}" != "${pkgver}" && "${_version}" != "${pkgver}+"* ]]; then
    echo "ERROR: VERSION '${_version}' 与 pkgver ${pkgver} 不一致" >&2
    return 1
  fi
}

check() {
  # 两个二进制都是静态链接，可直接在本机构建环境里冒烟。
  "${srcdir}/facade" --version | grep -qF "facade ${pkgver}"
  file "${srcdir}/facade" "${srcdir}/facade-mcp" | grep -q 'static-pie linked'
}

package() {
  install -Dm755 "${srcdir}/facade" "${pkgdir}/usr/bin/facade"
  install -Dm755 "${srcdir}/facade-mcp" "${pkgdir}/usr/bin/facade-mcp"
  install -Dm644 "${srcdir}/LICENSE.txt" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
