# Maintainer: Rotko Networks <ops@rotko.net>
pkgname=agy-recursive-delegate-git
pkgver=0.1.0.r1.g2de4a8a
pkgrel=1
pkgdesc="Antigravity plugin for recursive subagent delegation & multi-browser CDP (Note: spends Antigravity quotas/credits faster)"
arch=('any')
url="https://github.com/rotkonetworks/agy-recursive-delegate"
license=('MIT' 'Apache-2.0')
depends=('bash')
makedepends=('git')
optdepends=(
  'google-chrome: Google Chrome CDP browser backend'
  'chromium: Chromium CDP browser backend'
  'brave-bin: Brave CDP browser backend'
  'microsoft-edge-stable-bin: Microsoft Edge CDP browser backend'
  'gamb: optional local sandboxed MCP offload to stretch Antigravity quotas'
)
provides=('agy-recursive-delegate')
conflicts=('agy-recursive-delegate')
install='agy-recursive-delegate-git.install'
source=("${pkgname}::git+https://github.com/rotkonetworks/agy-recursive-delegate.git")
sha256sums=('SKIP')

pkgver() {
  cd "${srcdir}/${pkgname}"
  printf "0.1.0.r%s.g%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

package() {
  cd "${srcdir}/${pkgname}"
  local dest="${pkgdir}/usr/share/agy-recursive-delegate"
  install -d "${dest}"
  install -m644 plugin.json README.md mcp_config.example.json "${dest}/"

  install -d "${dest}/rules"
  install -m644 rules/AGENTS.md "${dest}/rules/"

  install -d "${dest}/skills/recursive-delegate/references"
  install -d "${dest}/skills/recursive-delegate/scripts"
  install -m644 skills/recursive-delegate/SKILL.md "${dest}/skills/recursive-delegate/"
  install -m644 skills/recursive-delegate/references/*.md "${dest}/skills/recursive-delegate/references/"
  install -m755 skills/recursive-delegate/scripts/launch-cdp-browser.sh "${dest}/skills/recursive-delegate/scripts/"
}
