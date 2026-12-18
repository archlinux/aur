# Maintainer: chen-shuhan <2502820816@qq.com>
# 非官方社区打包
# 上游: https://github.com/mquan/llmao

pkgname=llmao
pkgver=0.6.0
pkgrel=1
pkgdesc="Type prompts directly in your shell to launch coding agents"
arch=('any')
url="https://github.com/mquan/llmao"
license=('MIT')
depends=('zsh')
optdepends=(
  'bash: Bash shell integration'
  'fish: Fish shell integration'
  'claude-code: Claude Code agent'
  'codex: Codex agent'
  'opencode: OpenCode agent'
  'gemini-cli: Gemini CLI agent'
)
source=("llmao-v${pkgver}.tar.gz::https://github.com/mquan/llmao/releases/download/v${pkgver}/llmao-v${pkgver}.tar.gz")
sha256sums=('130c864459c5b7f904c44c7fb57a2cd0b5a1cd790d8660bdd0c95b8ed20386f4')
install=llmao.install

package() {
  cd "${srcdir}"
  # 复用上游 install.sh 安装到 /usr/share/llmao
  XDG_DATA_HOME="${pkgdir}/usr/share" sh ./install.sh --shell zsh

  install -d "${pkgdir}/usr/bin"
  ln -s ../share/llmao/llmao "${pkgdir}/usr/bin/llmao"

  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
