# Maintainer: renyuneyun (Rui Zhao) <email@ryey.icu>
pkgname=ai-sandbox
pkgver=0.10.2
pkgrel=1
pkgdesc="Sandboxed coding-agent runtime (Claude Code, Codex, OpenCode) with git push protection"
arch=('any')
url="https://github.com/renyuneyun/ai-sandbox"
license=('Apache')
depends=('docker')
optdepends=('nodejs: runtime for the optional on-host Playwright MCP browser service'
            'chromium: preferred (system) browser driven by the optional Playwright MCP browser service; falls back to Playwright'"'"'s auto-installed own chromium'
            'playwright-mcp: the Playwright MCP server for the optional on-host browser service (AUR)'
            'bash-completion: enables tab-completion for ai-sandbox and oc-sandbox in bash'
            'zsh: enables tab-completion for ai-sandbox and oc-sandbox in zsh')
source=()
sha256sums=()

_repodir="$(realpath ..)"

package() {
    # Reuse the canonical layout from install.sh so the script and package
    # cannot drift. --no-systemd keeps the unit out of the per-user directory;
    # the package installs its own copy under /usr/lib/systemd/user below.
    # Output is suppressed because the staging prefix is not a user install.
    bash "$_repodir/install.sh" --prefix "$pkgdir/usr" --no-systemd >/dev/null

    # systemd user unit installed to the packaged user-unit directory. Fill in
    # the launcher's absolute path (the @PLAYWRIGHT_MCP_BIN@ marker) at package
    # time; install.sh is told to skip its per-user copy.
    mkdir -p "$pkgdir/usr/lib/systemd/user"
    sed "s|@PLAYWRIGHT_MCP_BIN@|/usr/share/ai-sandbox/playwright-mcp|g" \
        "$_repodir/share/ai-sandbox/systemd/ai-sandbox-playwright.service" \
        > "$pkgdir/usr/lib/systemd/user/ai-sandbox-playwright.service"
    chmod 644 "$pkgdir/usr/lib/systemd/user/ai-sandbox-playwright.service"
}
