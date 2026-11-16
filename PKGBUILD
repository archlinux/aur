# Maintainer: renyuneyun (Rui Zhao) <email@ryey.icu>
pkgname=ai-sandbox
pkgver=0.9.0
pkgrel=1
pkgdesc="Sandboxed coding-agent runtime (Claude Code, Codex, OpenCode) with git push protection"
arch=('any')
url="https://github.com/renyuneyuny/claude-sandboxed"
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
    install -Dm755 "$_repodir/bin/ai-sandbox" "$pkgdir/usr/bin/ai-sandbox"
    install -Dm755 "$_repodir/bin/oc-sandbox" "$pkgdir/usr/bin/oc-sandbox"
    # Short alias and per-tool entrypoints: symlinks; the launcher auto-detects
    # the chosen tool from the invoked name (asb-claude / asb-codex / asb-opencode).
    ln -s ai-sandbox "$pkgdir/usr/bin/asb"
    ln -s ai-sandbox "$pkgdir/usr/bin/asb-claude"
    ln -s ai-sandbox "$pkgdir/usr/bin/asb-codex"
    ln -s ai-sandbox "$pkgdir/usr/bin/asb-opencode"
    ln -s oc-sandbox "$pkgdir/usr/bin/ocs"
    install -Dm644 "$_repodir/share/ai-sandbox/docker-compose.yml" "$pkgdir/usr/share/ai-sandbox/docker-compose.yml"
    install -Dm755 "$_repodir/share/ai-sandbox/git-wrapper" "$pkgdir/usr/share/ai-sandbox/git-wrapper"
    install -Dm644 "$_repodir/share/ai-sandbox/config.example.yaml" "$pkgdir/usr/share/ai-sandbox/config.example.yaml"
    # Launcher for the optional host-side Playwright MCP browser service; invoked
    # by the systemd user unit. Lives in the package data dir (like git-wrapper)
    # and is referenced by absolute path.
    install -Dm755 "$_repodir/share/ai-sandbox/playwright-mcp" "$pkgdir/usr/share/ai-sandbox/playwright-mcp"
    # Shared shell library sourced by bin/ai-sandbox and bin/oc-sandbox.
    for _lib in common mounts docker bwrap host seatbelt; do
        install -Dm644 "$_repodir/share/ai-sandbox/lib/$_lib.sh" "$pkgdir/usr/share/ai-sandbox/lib/$_lib.sh"
    done
    install -Dm644 "$_repodir/share/ai-sandbox/seatbelt/base.sbpl" "$pkgdir/usr/share/ai-sandbox/seatbelt/base.sbpl"
    # Shell completions (bash + zsh). Authoritative copies under the data dir;
    # the shell-specific dirs auto-load for bash-completion / zsh compinit.
    install -Dm644 "$_repodir/share/ai-sandbox/completions/ai-sandbox.bash" "$pkgdir/usr/share/ai-sandbox/completions/ai-sandbox.bash"
    install -Dm644 "$_repodir/share/ai-sandbox/completions/_ai-sandbox" "$pkgdir/usr/share/ai-sandbox/completions/_ai-sandbox"
    install -Dm644 "$_repodir/share/ai-sandbox/completions/oc-sandbox.bash" "$pkgdir/usr/share/ai-sandbox/completions/oc-sandbox.bash"
    install -Dm644 "$_repodir/share/ai-sandbox/completions/_oc-sandbox" "$pkgdir/usr/share/ai-sandbox/completions/_oc-sandbox"
    install -Dm644 "$_repodir/share/ai-sandbox/completions/ai-sandbox.bash" "$pkgdir/usr/share/bash-completion/completions/ai-sandbox"
    ln -s ai-sandbox "$pkgdir/usr/share/bash-completion/completions/asb"
    ln -s ai-sandbox "$pkgdir/usr/share/bash-completion/completions/asb-claude"
    ln -s ai-sandbox "$pkgdir/usr/share/bash-completion/completions/asb-codex"
    ln -s ai-sandbox "$pkgdir/usr/share/bash-completion/completions/asb-opencode"
    install -Dm644 "$_repodir/share/ai-sandbox/completions/oc-sandbox.bash" "$pkgdir/usr/share/bash-completion/completions/oc-sandbox"
    ln -s oc-sandbox "$pkgdir/usr/share/bash-completion/completions/ocs"
    install -Dm644 "$_repodir/share/ai-sandbox/completions/_ai-sandbox" "$pkgdir/usr/share/zsh/site-functions/_ai-sandbox"
    install -Dm644 "$_repodir/share/ai-sandbox/completions/_oc-sandbox" "$pkgdir/usr/share/zsh/site-functions/_oc-sandbox"
    # systemd user unit installed to the packaged user-unit directory. Fill in
    # the launcher's absolute path (the @PLAYWRIGHT_MCP_BIN@ marker) at package
    # time.
    mkdir -p "$pkgdir/usr/lib/systemd/user"
    sed "s|@PLAYWRIGHT_MCP_BIN@|/usr/share/ai-sandbox/playwright-mcp|g" \
        "$_repodir/share/ai-sandbox/systemd/ai-sandbox-playwright.service" \
        > "$pkgdir/usr/lib/systemd/user/ai-sandbox-playwright.service"
    chmod 644 "$pkgdir/usr/lib/systemd/user/ai-sandbox-playwright.service"
}
