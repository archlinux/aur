pkgname=snowflake-pt-client-bin
pkgver=2.15.5
pkgrel=1
pkgdesc='Pluggable Transport using WebRTC, inspired by Flashproxy'
url=https://gitlab.torproject.org/tpo/anti-censorship/pluggable-transports/snowflake
arch=(x86_64)
license=(BSD-3-Clause)
depends=(tor)
optdepends=(torbrowser-launcher)
backup=(etc/tor/snowflake)
install=$pkgname.install
options=(!debug)
source=(snowflake-v$pkgver.tar.gz::$url/-/jobs/1899467/artifacts/raw/snowflake-v$pkgver.tar.gz
        snowflake)
b2sums=(686c4352d063a52787e21d4eacc7f65d099c22236c71fa77def4520d5ffba2cde46f7e9ed10c8648114dffdc98b1bfca5729036109852d6dc432f284bd60fa85
        bea7b65494bb5cce0899ed2fbd3f3122527e8d1dcae9f647305eed6333c1d4136ddd4cc107de5e5405129ee2fc6f1c9370ee79a7ff9e5f63e9d253d73c7284da)

package() {
    install -Dm 755 snowflake-v$pkgver/client/client $pkgdir/usr/bin/snowflake-client
    install -Dm 644 snowflake -t $pkgdir/etc/tor
    install -Dm 644 snowflake-v$pkgver/doc/snowflake-client.1 -t $pkgdir/usr/share/man/man1
    install -Dm 644 snowflake-v$pkgver/LICENSE -t $pkgdir/usr/share/licenses/snowflake-client
}
