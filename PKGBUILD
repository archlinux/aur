# Maintainer: Nitin Shankar Madhu <nmadhu at umich dot edu>
pkgname=jackal-agent
pkgver=0.2.1
pkgrel=1
pkgdesc='Jac-native terminal coding agent with an interactive jackal CLI'
arch=(x86_64)
url=https://github.com/chess10kp/jackal
license=(MIT)
depends=(glibc openssl ca-certificates git ripgrep)
optdepends=('nodejs>=18: JavaScript extension host')
conflicts=(jackal jackal-agent-git)
_neo=0.8.4
_compiler=neojac-$_neo-linux-$CARCH.gz
source=("jackal-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
        "https://github.com/jaseci-labs/neojac/releases/download/v$_neo/$_compiler"
        LICENSE)
noextract=("$_compiler")
sha256sums=('c77087257886c375d6a6d14eb1ec39509da87204c33ddbd0d91864ffcc041bda'
            '2fb664d2718c0951459ccbc1e91a418afa3189eac8dc26042b5adba0f3d561de'
            '7e19c23e45c24985f9e96fbff693cd0464ad6ca2e1cf2f9df5bdb7bc93f83009')

prepare() {
    gzip -dc "$_compiler" > neojac
    chmod 755 neojac
    cd "jackal-$pkgver/app"
    "$srcdir/neojac" install --frozen
}

build() {
    cd "jackal-$pkgver/app"
    "$srcdir/neojac" build jackal -o .jac/bin/jackal --release
}

check() {
    cd "jackal-$pkgver/app"
    .jac/bin/jackal --version | grep -Fx "jackal $pkgver"
    .jac/bin/jackal --help | grep -F 'Usage: jackal'
}

package() {
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    cd "jackal-$pkgver/app"
    install -Dm755 .jac/bin/jackal "$pkgdir/usr/bin/jackal"
    install -Dm644 plugin_host/{host.mjs,pi_shim.mjs,pi_surface.json,package.json} -t "$pkgdir/usr/lib/jackal-agent/plugin_host"
}
