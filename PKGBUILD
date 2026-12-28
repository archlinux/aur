# Maintainer: Nitin Shankar Madhu <nmadhu at umich dot edu>
pkgname=jackal-agent-bin
pkgver=0.2.1
pkgrel=1
pkgdesc='Jac-native terminal coding agent with an interactive jackal CLI'
arch=(x86_64)
url=https://github.com/chess10kp/jackal
license=(MIT)
depends=(glibc openssl ca-certificates git ripgrep)
optdepends=('nodejs>=18: JavaScript extension host')
provides=("jackal-agent=$pkgver")
conflicts=(jackal jackal-agent jackal-agent-git)
options=('!strip' '!debug')
source=("$url/releases/download/v$pkgver/jackal-$pkgver-linux-$CARCH.tar.gz")
sha256sums=('eb874d8e4da941bfe8bd65409fbdc49a4265835dba0f7f7e5e0db521febbda3a')

check() {
    cd "jackal-$pkgver-linux-$CARCH"
    bin/jackal --version | grep -Fx "jackal $pkgver"
    bin/jackal --help | grep -F 'Usage: jackal'
}

package() {
    cd "jackal-$pkgver-linux-$CARCH"
    install -Dm755 bin/jackal "$pkgdir/usr/bin/jackal"
    install -Dm644 -t "$pkgdir/usr/lib/jackal-agent/plugin_host" lib/jackal-agent/plugin_host/*
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
