# Maintainer: Joop Kiefte <ikojba at gmail dot com>
#
# Installs gozellij system-wide and takes gezellij's place.
#
# The replacement is deliberate and it is safe in one specific way worth knowing: removing
# gezellij-git takes /usr/bin/gezellij with it, and the login block that package's setup script
# wrote into your profile guards on `[ -x "$GEZELLIJ_BIN" ]`. So the moment the binary is gone that
# block stops doing anything, by its own condition, without editing a single dotfile. You are left
# with a login that starts nothing until you run `gozellij login-setup -install`, which is a state
# you can log in from.
pkgname=gozellij-git
pkgver=0.r307.552026f
pkgrel=1
pkgdesc="gozellij - a host-native process fabric with a terminal UI, in Go (replaces gezellij)"
arch=('x86_64' 'aarch64')
url="https://github.com/LaPingvino/gozellij"
license=('MIT')
depends=('glibc')  # PIE needs its dynamic loader; pure Go otherwise (CGO_ENABLED=0)
makedepends=('go' 'git')
provides=('gozellij')
conflicts=('gozellij' 'gezellij-git' 'gezellij')
replaces=('gezellij-git' 'gezellij')
install="${pkgname}.install"
source=("git+https://github.com/LaPingvino/gozellij.git")
sha256sums=('SKIP')

pkgver() {
    cd "${srcdir}/gozellij"
    printf "0.r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

build() {
    cd "${srcdir}/gozellij"
    export CGO_ENABLED=0
    export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
    go build -ldflags "-s -w -X main.Version=${pkgver}" -o build/gozellij ./cmd/gozellij
    go build -ldflags "-s -w -X main.Version=${pkgver}" -o build/gozellijd ./cmd/gozellijd
}

check() {
    cd "${srcdir}/gozellij"
    go vet ./...
    # Only the packages that need nothing of the machine they run on.
    #
    # The first version of this ran fabric and daemon too, and on a real build it took most of a
    # minute and then hung. Those two spawn processes, open ptys, wait for signals and time out
    # deliberately - which is right on a machine somebody uses and wrong to demand of a build host,
    # for exactly the reason the emulator's tests were already excluded. A build that hangs is
    # worse than a build that checks less.
    #
    # Left out, and listed so nobody reads a passing build as "it was all checked":
    #
    #   internal/fabric   spawns processes and ptys   (make test)
    #   internal/daemon   unix sockets, signals       (make test)
    #   internal/vt/...   drives a real tmux          (make conform)
    #   scripts/          drives a real pty           (make acceptance)
    #
    # `make check` on a workstation runs all of it. That is where the promises are kept.
    go test ./internal/ipc/ ./internal/status/ ./internal/ula/ ./cmd/...
}

package() {
    cd "${srcdir}/gozellij"
    install -Dm755 build/gozellij  "${pkgdir}/usr/bin/gozellij"
    install -Dm755 build/gozellijd "${pkgdir}/usr/bin/gozellijd"

    # The systemd *user* unit, generated from the one in the repo rather than copied: that one
    # names ~/.local/bin for a `make install`, and there is no reason for two files that say the
    # same thing to drift apart.
    install -dm755 "${pkgdir}/usr/lib/systemd/user"
    sed 's|^ExecStart=.*|ExecStart=/usr/bin/gozellijd|' packaging/systemd/gozellijd.service \
        > "${pkgdir}/usr/lib/systemd/user/gozellijd.service"
    chmod 644 "${pkgdir}/usr/lib/systemd/user/gozellijd.service"

    install -Dm644 LICENSE    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 README.md  "${pkgdir}/usr/share/doc/${pkgname}/README.md"
    install -Dm644 DESIGN.md  "${pkgdir}/usr/share/doc/${pkgname}/DESIGN.md"
    install -Dm644 docs/REPLACING_GEZELLIJ.md "${pkgdir}/usr/share/doc/${pkgname}/REPLACING_GEZELLIJ.md"
}
