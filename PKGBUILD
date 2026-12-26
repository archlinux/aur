# Maintainer: Nitin Shankar Madhu <nmadhu at umich dot edu>
pkgname=jackal-agent-git
pkgver=r75.g8f8ebfb
pkgrel=1
pkgdesc='Jac-native terminal coding agent with CLI and interactive TUI'
arch=(x86_64)
url=https://github.com/chess10kp/jackal
license=(MIT)
depends=(glibc openssl ca-certificates git ripgrep)
optdepends=('nodejs>=18: JavaScript extension host')
provides=(jackal-agent)
conflicts=(jackal-agent)
_neo=0.7.1
_compiler=neojac-$_neo-linux-x86_64.gz
source=("git+$url.git#branch=main"
        "https://github.com/jaseci-labs/neojac/releases/download/v$_neo/$_compiler"
        LICENSE)
noextract=("$_compiler")
sha256sums=('SKIP'
            'ed96901271f861a47b24f4bc99961c88ac1e1fd41a3cc10bdf2a7746c3bb0b3b'
            '7e19c23e45c24985f9e96fbff693cd0464ad6ca2e1cf2f9df5bdb7bc93f83009')

pkgver() {
    cd jackal
    printf 'r%s.g%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
    gzip -dc "$_compiler" > neojac
    chmod 755 neojac
    cd jackal/app
    # Resolve the packaged sidecar, never a host.mjs from the user's cwd.
    sed -i '/^    cwd = os.getcwd();/,/^    candidates.append/ c\    candidates = ["/usr/lib/jackal-agent/plugin_host/host.mjs"];' agent/impl/plugin_bridge_support.impl.jac
    "$srcdir/neojac" install --frozen
}

build() {
    cd jackal/app
    "$srcdir/neojac" build jackal -o .jac/bin/jackal --release
    "$srcdir/neojac" build jackal_tui -o .jac/bin/jackal-tui --release
}

check() {
    cd jackal/app
    JACKAL_AGENT_DIR="$srcdir/test-home" JACKAL_MODEL=mock .jac/bin/jackal -p hello | grep -Fx 'mock: hello'
}

package() {
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    cd jackal/app
    install -Dm755 .jac/bin/jackal "$pkgdir/usr/bin/jackal-agent"
    install -Dm755 .jac/bin/jackal-tui "$pkgdir/usr/bin/jackal-agent-tui"
    install -Dm644 plugin_host/{host.mjs,pi_shim.mjs,pi_surface.json,package.json} -t "$pkgdir/usr/lib/jackal-agent/plugin_host"
}
