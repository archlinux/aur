# Maintainer: renyuneyun (Rui Zhao) <email@ryey.icu>
#
# This directory is the AUR package source. It is published as-is (plus
# .SRCINFO and LICENSE) to https://aur.archlinux.org/ai-sandbox.git, so the
# files here must stay flat -- the AUR pre-receive hook rejects subdirectories
# and requires PKGBUILD in every pushed commit. See "Publishing to the AUR"
# in docs/development.md.
#
# source= downloads the tagged release rather than this checkout, so the
# package is reproducible from the AUR alone. install.sh still owns the
# installed file layout; this file only adds the packaged systemd unit.
pkgname=ai-sandbox
pkgver=0.11.1
pkgrel=1
pkgdesc="Sandboxed coding-agent runtime with git push protection"
arch=('any')
url="https://github.com/renyuneyun/ai-sandbox"
license=('Apache-2.0')
depends=('bash')
optdepends=('bubblewrap: host-native sandbox backend on Linux (the default there)'
            'docker: container sandbox backend'
            'docker-compose: the docker compose plugin, needed by the Docker backend'
            'yq: configuration-file support (only when config files are used)'
            'nodejs: runtime for the optional on-host Playwright MCP browser service'
            'chromium: preferred browser for the optional Playwright MCP service'
            'playwright-mcp: the Playwright MCP server for the optional on-host browser service (AUR)'
            'bash-completion: tab-completion for ai-sandbox and oc-sandbox in bash'
            'zsh: tab-completion for ai-sandbox and oc-sandbox in zsh')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
# GitHub's generated archives are byte-stable in practice but can be rebuilt;
# if a checksum mismatch ever appears, run `updpkgsums` and rebuild.
sha256sums=('e757cc67452fbcf6788eddc84ac9367c852baeff18782867a5dc9f36ddefdceb')

package() {
    cd "$srcdir/$pkgname-$pkgver"

    # Reuse the canonical layout from install.sh so the script and package
    # cannot drift. --no-systemd keeps the unit out of the per-user directory;
    # the package installs its own copy under /usr/lib/systemd/user below.
    # Output is suppressed because the staging prefix is not a user install.
    bash ./install.sh --prefix "$pkgdir/usr" --no-systemd >/dev/null

    # systemd user unit installed to the packaged user-unit directory. Fill in
    # the launcher's absolute path (the @PLAYWRIGHT_MCP_BIN@ marker) at package
    # time; install.sh is told to skip its per-user copy.
    install -Dm644 share/ai-sandbox/systemd/ai-sandbox-playwright.service \
        "$pkgdir/usr/lib/systemd/user/ai-sandbox-playwright.service"
    sed -i "s|@PLAYWRIGHT_MCP_BIN@|/usr/share/ai-sandbox/playwright-mcp|g" \
        "$pkgdir/usr/lib/systemd/user/ai-sandbox-playwright.service"
}
