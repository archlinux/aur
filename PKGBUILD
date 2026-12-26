# Maintainer: Nitin Shankar Madhu <nmadhu at umich dot edu>
pkgname=jackal-agent
pkgver=0.1.0.r75.g8f8ebfb
pkgrel=2
pkgdesc='Jac-native terminal coding agent with jackal (TUI) and jackal-agent (CLI)'
arch=(x86_64)
url=https://github.com/chess10kp/jackal
license=(MIT)
depends=(glibc openssl ca-certificates git ripgrep)
optdepends=('nodejs>=18: JavaScript extension host')
conflicts=(jackal jackal-agent-git)
_commit=8f8ebfbcb3e1cbf81656991994427966e86ff6e8
_neo=0.7.1
_compiler=neojac-$_neo-linux-$CARCH.gz
source=("jackal-$_commit.tar.gz::$url/archive/$_commit.tar.gz"
        "https://github.com/jaseci-labs/neojac/releases/download/v$_neo/$_compiler"
        LICENSE)
noextract=("$_compiler")
sha256sums=('b48b53b1860a9cfdf23ed7be3133561a4d4d3a525a3839c832c9acf6b8e40f1a'
            'ed96901271f861a47b24f4bc99961c88ac1e1fd41a3cc10bdf2a7746c3bb0b3b'
            '7e19c23e45c24985f9e96fbff693cd0464ad6ca2e1cf2f9df5bdb7bc93f83009')

prepare() {
    gzip -dc "$_compiler" > neojac
    chmod 755 neojac
    cd "jackal-$_commit/app"
    # Resolve the packaged sidecar, never a host.mjs from the user's cwd.
    sed -i '/^    cwd = os.getcwd();/,/^    candidates.append/ c\    candidates = ["/usr/lib/jackal-agent/plugin_host/host.mjs"];' agent/impl/plugin_bridge_support.impl.jac
    "$srcdir/neojac" install --frozen
}

build() {
    cd "jackal-$_commit/app"
    "$srcdir/neojac" build jackal -o .jac/bin/jackal --release
    "$srcdir/neojac" build jackal_tui -o .jac/bin/jackal-tui --release
}

check() {
    cd "jackal-$_commit/app"
    JACKAL_AGENT_DIR="$srcdir/test-home" JACKAL_MODEL=mock .jac/bin/jackal -p hello | grep -Fx 'mock: hello'
}

package() {
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    cd "jackal-$_commit/app"
    install -Dm755 .jac/bin/jackal "$pkgdir/usr/bin/jackal-agent"
    install -Dm755 .jac/bin/jackal-tui "$pkgdir/usr/bin/jackal"
    install -Dm644 plugin_host/{host.mjs,pi_shim.mjs,pi_surface.json,package.json} -t "$pkgdir/usr/lib/jackal-agent/plugin_host"
}
