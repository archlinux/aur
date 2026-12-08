# Maintainer: Supine <supinepandoraggg@gmail.com>
#
# Packaging notes — deliberate deltas from upstream's deploy/install.sh
# (a Debian-oriented installer):
#
# - Upstream has no tags/releases; this package tracks master via pkgver().
# - Unit and sysusers files are kept as standalone files in this AUR repo
#   (tproxy-server.service, tproxy-token-key.service, tproxy-server.conf)
#   and installed from $startdir in package(). Upstream's deploy/ tree is
#   not used for them.
# - The relay unit (tproxy-server.service) is a copy of upstream's
#   deploy/tproxy-server.service with these deltas applied — re-sync it if
#   upstream ever changes that file:
#     * ExecStart: /usr/local/bin -> /usr/bin
#     * Drops the mtproxy.service and tproxy-firewall.service references
#       (this package ships neither; MTProxy and the nftables backend-port
#       firewall are separate deployments — see the upstream README).
#       network-online.target ordering is kept.
#     * Requires=/After= now point at tproxy-token-key.service.
# - The persistent signing key (token.key) is NOT created by the package
#   script. A oneshot, tproxy-token-key.service (root, RemainAfterExit=yes),
#   runs upstream's deploy/ensure-token-key.sh verbatim (installed to
#   /usr/lib/tproxy-server/) on first start: it creates
#   /etc/tproxy-server/token.key (32 bytes, tproxy:tproxy, mode 0400) only
#   if absent and never overwrites an existing key. The relay Requires= it,
#   so the key always exists before the server starts (the server itself
#   refuses to start without a compliant key).
# - The service account is created by the sysusers.d snippet (fully locked
#   `u! tproxy`), mirroring upstream's
#   `useradd --system --home /nonexistent --shell /usr/sbin/nologin tproxy`.
# - tproxy-server.install only re-applies the root:tproxy ownership/modes that
#   pacman cannot set and runs sysusers first; it never touches secrets.
# - Not shipped (separate upstreams/deployments, see upstream README):
#   MTProxy itself, Caddy, the nftables firewall unit/rules,
#   refresh-mtproxy-config.{service,timer,sh}, update-relay.sh, install*.sh.

pkgname=tproxy-server
pkgver=0.r33.gc8adb8b # recomputed by pkgver() below
pkgrel=1
pkgdesc="Proof-of-concept WEB proxy server for Telegram"
arch=('x86_64')
url="https://github.com/telegramdesktop/tproxy-server"
# Upstream ships no LICENSE file (the GitHub license API reports none too).
license=('unknown')
depends=()
makedepends=('git' 'go')
optdepends=(
    'caddy: HTTPS frontend reverse proxy; the upstream README deployment layout expects one'
)
backup=(
    'etc/tproxy-server/config.json'
    'etc/tproxy-server/profiles.json'
)
install=tproxy-server.install
source=("git+https://github.com/telegramdesktop/tproxy-server.git")
sha256sums=('SKIP')

pkgver() {
    cd "$pkgname"
    # No upstream tags exist: version = 0.r<commit-count>.g<short-sha> of
    # master. To pin a specific build, append #commit=<full-sha> to the
    # source URL and adjust this accordingly.
    printf '0.r%s.g%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

build() {
    cd "$pkgname"
    export GOCACHE="$srcdir/go-build"
    export GOPATH="$srcdir/go"
    # Same build upstream's deploy/install.sh uses (the README "Manual
    # integration" section omits the -ldflags; they only strip debug info
    # and the symbol table).
    go build -trimpath -ldflags='-s -w' -o tproxy-server ./cmd/tproxy-server
}

check() {
    cd "$pkgname"
    export GOCACHE="$srcdir/go-build"
    export GOPATH="$srcdir/go"
    # Self-contained; the Caddy-dependent test skips itself unless
    # TPROXY_CADDY_BIN is set.
    go test ./...
}

package() {
    cd "$pkgname"

    install -Dm0755 tproxy-server "$pkgdir/usr/bin/tproxy-server"

    # Service account (sysusers.d) — standalone file in this repo.
    install -Dm0644 "$startdir/tproxy-server.conf" \
        "$pkgdir/usr/lib/sysusers.d/tproxy-server.conf"

    # Systemd units — standalone files in this repo.
    install -d -m0755 "$pkgdir/usr/lib/systemd/system"
    install -m0644 "$startdir/tproxy-server.service" \
        "$pkgdir/usr/lib/systemd/system/tproxy-server.service"
    install -m0644 "$startdir/tproxy-token-key.service" \
        "$pkgdir/usr/lib/systemd/system/tproxy-token-key.service"

    # Key provisioner: upstream's deploy/ensure-token-key.sh, reused verbatim.
    install -Dm0755 deploy/ensure-token-key.sh \
        "$pkgdir/usr/lib/tproxy-server/ensure-token-key.sh"

    # Config layout; tproxy-server.install fixes ownership to root:tproxy
    # (pacman extracts everything as root:root, and pacman's sysusers hook
    # runs after package scripts). Modes mirror deploy/install.sh.
    install -d -m0750 "$pkgdir/etc/tproxy-server"
    install -m0640 config.example.json "$pkgdir/etc/tproxy-server/config.json"
    install -m0400 profiles.example.json "$pkgdir/etc/tproxy-server/profiles.json"
}
