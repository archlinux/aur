# Maintainer: ARafayS <arafays@users.noreply.github.com>
# Template for the GitHub Actions release pipeline (.github/workflows/release.yml):
#   - pkgver is sed-replaced with the git tag (v* stripped)
#   - cd55b61b65068ddc975fadf52798f850539636a951259fe0e2172974cfdf4b55 / 50ec428b475bba79b6eb76b78c6aace6c2ee990d50eacddfec0ef14278d289dc are replaced with real sha256sums
# The action (KSXGitHub/github-actions-deploy-aur) regenerates .SRCINFO on push.
pkgname=agent-context-viewer-bin
pkgver=0.2.1
pkgrel=1
pkgdesc="TUI that shows how AI coding agents assemble context (Pi, Codex, Claude Code, opencode, Cursor, VS Code)"
arch=('x86_64' 'aarch64')
url="https://github.com/arafays/agent-context-viewer"
license=('MIT')
depends=('glibc')
options=('!strip')
source_x86_64=("acv-linux-x64::https://github.com/arafays/agent-context-viewer/releases/download/v${pkgver}/acv-linux-x64")
source_aarch64=("acv-linux-aarch64::https://github.com/arafays/agent-context-viewer/releases/download/v${pkgver}/acv-linux-aarch64")
sha256sums_x86_64=('cd55b61b65068ddc975fadf52798f850539636a951259fe0e2172974cfdf4b55')
sha256sums_aarch64=('50ec428b475bba79b6eb76b78c6aace6c2ee990d50eacddfec0ef14278d289dc')

package() {
  case "$CARCH" in
    x86_64)  _asset="acv-linux-x64" ;;
    aarch64) _asset="acv-linux-aarch64" ;;
  esac
  install -Dm755 "$srcdir/$_asset" "$pkgdir/usr/bin/acv"
}
