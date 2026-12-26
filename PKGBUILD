# Maintainer: ARafayS <arafays@users.noreply.github.com>
# Template for the GitHub Actions release pipeline (.github/workflows/release.yml):
#   - pkgver is sed-replaced with the git tag (v* stripped)
#   - cb594ee469ca748217e353cbc888493b512ebb02480a56d28fa0e4ad4febd523 / e996193d1263f8f1784aa9259c4015baff4ad1d45703baf7330fdb28baa6c3a6 are replaced with real sha256sums
# The action (KSXGitHub/github-actions-deploy-aur) regenerates .SRCINFO on push.
pkgname=agent-context-viewer-bin
pkgver=0.3.0
pkgrel=1
pkgdesc="TUI that shows how AI coding agents assemble context (Pi, Codex, Claude Code, opencode, Cursor, VS Code)"
arch=('x86_64' 'aarch64')
url="https://github.com/arafays/agent-context-viewer"
license=('MIT')
depends=('glibc')
options=('!strip')
source_x86_64=("acv-linux-x64::https://github.com/arafays/agent-context-viewer/releases/download/v${pkgver}/acv-linux-x64")
source_aarch64=("acv-linux-aarch64::https://github.com/arafays/agent-context-viewer/releases/download/v${pkgver}/acv-linux-aarch64")
sha256sums_x86_64=('cb594ee469ca748217e353cbc888493b512ebb02480a56d28fa0e4ad4febd523')
sha256sums_aarch64=('e996193d1263f8f1784aa9259c4015baff4ad1d45703baf7330fdb28baa6c3a6')

package() {
  case "$CARCH" in
    x86_64)  _asset="acv-linux-x64" ;;
    aarch64) _asset="acv-linux-aarch64" ;;
  esac
  install -Dm755 "$srcdir/$_asset" "$pkgdir/usr/bin/acv"
}
