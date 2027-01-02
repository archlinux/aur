# Maintainer: Rotko Networks <ops@rotko.net>
pkgname=agy-recursive-delegate-git
pkgver=0.2.0.r8.g661d7aa
pkgrel=1
pkgdesc="Antigravity plugin for recursive subagent delegation & multi-browser CDP (Note: spends Antigravity quotas/credits faster)"
arch=('any')
url="https://github.com/rotkonetworks/agy-recursive-delegate"
license=('MIT' 'Apache-2.0')
depends=('bash' 'git')
makedepends=('git')
optdepends=(
  'google-chrome: Google Chrome CDP browser backend'
  'chromium: Chromium CDP browser backend'
  'brave-bin: Brave CDP browser backend'
  'microsoft-edge-stable-bin: Microsoft Edge CDP browser backend'
  'curl: CDP endpoint readiness checks (/json/version)'
  'wl-clipboard: Wayland clipboard support for pack-patch-prompt.sh'
  'xclip: X11 clipboard support for pack-patch-prompt.sh'
  'gamb: optional local sandboxed MCP offload to stretch Antigravity quotas (https://github.com/rotkonetworks/gamb)'
  'zish: optional shell and feat runtime paired with gamb (https://github.com/rotkonetworks/zish)'
)
provides=('agy-recursive-delegate')
conflicts=('agy-recursive-delegate')
install='agy-recursive-delegate-git.install'
source=("${pkgname}::git+https://github.com/rotkonetworks/agy-recursive-delegate.git")
sha256sums=('SKIP')

pkgver() {
  cd "${srcdir}/${pkgname}"
  printf "0.2.0.r%s.g%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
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
  install -m755 skills/recursive-delegate/scripts/*.sh "${dest}/skills/recursive-delegate/scripts/"
}
