# Maintainer: lingdianshiren <ldsrwu@foxmail.com>

pkgname=srun-portal-bin
pkgver=0.3.0
pkgrel=1
pkgdesc="Prebuilt Rust client for Srun portal authentication and reconnect"
arch=('x86_64')
url="https://github.com/lingdiansr/srun-portal"
license=('AGPL-3.0-or-later')
depends=('glibc' 'libgcc')
provides=('srun-portal')
conflicts=('srun-portal')
options=('!strip')
source=("srun-portal-v$pkgver-$CARCH-unknown-linux-gnu::https://github.com/lingdiansr/srun-portal/releases/download/v$pkgver/srun-portal-v$pkgver-$CARCH-unknown-linux-gnu"
        "LICENSE::https://raw.githubusercontent.com/lingdiansr/srun-portal/v$pkgver/LICENSE")
sha256sums=('84e8a0e0ff6bd8848e5fc1ade8324b622726b7fa46646c113a04fbff1a2a88f0'
            'd8a6cc31abc16b6748c7a21f21611f5a1ec33f67d22ca23d7da1c19b95496bee')

package() {
  install -Dm755 "$srcdir/srun-portal-v$pkgver-$CARCH-unknown-linux-gnu" \
    "$pkgdir/usr/bin/srun-portal"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
