pkgname=iroh-bin
pkgver=1.7.0
pkgrel=1
pkgdesc='Relay and DNS servers for iroh, p2p QUIC connections dialed by public key (prebuilt binaries)'
arch=(x86_64 aarch64)
url='https://github.com/n0-computer/iroh'
license=('MIT OR Apache-2.0')
depends=(glibc libgcc_s.so)
provides=("iroh=$pkgver" "iroh-relay=$pkgver" "iroh-dns-server=$pkgver")
conflicts=(iroh iroh-relay iroh-dns-server)
options=(!debug)
_release="$url/releases/download/v$pkgver"
source=("$pkgname-$pkgver-LICENSE-MIT::https://raw.githubusercontent.com/n0-computer/iroh/v$pkgver/LICENSE-MIT")
source_x86_64=("$_release/iroh-relay-v$pkgver-x86_64-unknown-linux-gnu.tar.gz"
               "$_release/iroh-dns-server-v$pkgver-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("$_release/iroh-relay-v$pkgver-aarch64-unknown-linux-gnu.tar.gz"
                "$_release/iroh-dns-server-v$pkgver-aarch64-unknown-linux-gnu.tar.gz")
b2sums=('6199e22bbd0f2b725a546573b59808ee998f1efb0654aa4d0991ef8ba6fd05355b8574474e99b5727c529eb286a065f09d4604fa377e5e5c8eb84cccbea8e7fd')
b2sums_x86_64=('f678a9f1f7002a31ff2a4bea846d05333cbfdfe734c19f012eeb324ecc8273af1b3b8e7edf89a4d934fccf98dddc82977cb22ab8c325c4260758e464df323687'
               '0648b5a731316b8694e0b7bcadbd200a13da3b4ebf3aa367945dadacd674f6a26128fb09706b8f9c5ab967ec5b0ebfc793515b429b29e41a10810b10a1b6531d')
b2sums_aarch64=('c265d8630d92222a73381093805b2cc765869c37da3711668936f4264e5e441d6b4ab2e6b6fb5fe47a87df5feb1717dcc6443f6cc37e73f7ee0280d4e8030a76'
                '9dcef137fc5ae17574260c7e0ce4723c2bfa50063c8ae7dfe1208f8da3e5dd6c17da683c9c78c439e2c13a6f8a374754ee7c5af12c0aabfc11e15a67f628ab22')

package() {
    install -Dm0755 -t "$pkgdir/usr/bin/" iroh-relay iroh-dns-server
    install -Dm0644 "$pkgname-$pkgver-LICENSE-MIT" "$pkgdir/usr/share/licenses/$pkgname/LICENSE-MIT"
}
