# Maintainer: Benny <zuiden@ilorentz.org>
pkgname=0security-bin
pkgver=0.47.0
pkgrel=1
pkgdesc='Persistent AI security agents that find and fix security risks (prebuilt, includes foxguard)'
arch=('x86_64' 'aarch64')
url='https://github.com/0sec-labs/0security'
license=('MIT OR Apache-2.0')
provides=("0security=$pkgver" 'foxguard')
conflicts=('0security' 'foxguard')
# Bun-compiled executables carry their bundle after the ELF payload; stripping corrupts them.
options=('!strip' '!debug')
_rel="$url/releases/download/v$pkgver"
_raw="https://raw.githubusercontent.com/0sec-labs/0security/v$pkgver"
source=("LICENSE-MIT-$pkgver::$_raw/LICENSE-MIT"
        "LICENSE-APACHE-$pkgver::$_raw/LICENSE-APACHE"
        "README-$pkgver.md::$_raw/README.md")
source_x86_64=("0security-$pkgver-x86_64::$_rel/0security-linux-x64"
               "foxguard-$pkgver-x86_64::$_rel/foxguard-linux-x64")
source_aarch64=("0security-$pkgver-aarch64::$_rel/0security-linux-arm64"
                "foxguard-$pkgver-aarch64::$_rel/foxguard-linux-arm64")
sha256sums=('d9e77d5f395475a2334ed5258000ca8d6d5ec896ed9fe281f229c076ea04d9c3'
            '9b99582fe11a8bccd147a2e0f0d9a033ba9d6841c47995e0661a47ff34631778'
            'c8077ee03c8493d217a64e1075c4767ad59134366f5c7580da276428a6af4122')
sha256sums_x86_64=('389767b75da548c66b22bffe2d54d1e5a8d07b0decaf07e3f511c16046aa64a6'
                   '33bbe771319ead6d1acf24ea88176be426cb19d3d54f63d14476e6027f14a696')
sha256sums_aarch64=('b5a12c82a370a488288b441cb95d047a9c112657f47138d241a9f817be5f1b6e'
                    'a933c985532519b582fc9f24b366fa6f2dac040d9795eb8226432271e5885b1d')

package() {
    install -Dm755 "0security-$pkgver-$CARCH" "$pkgdir/usr/bin/0security"
    ln -s 0security                           "$pkgdir/usr/bin/0"
    install -Dm755 "foxguard-$pkgver-$CARCH"  "$pkgdir/usr/bin/foxguard"
    install -Dm644 "LICENSE-MIT-$pkgver"      "$pkgdir/usr/share/licenses/$pkgname/LICENSE-MIT"
    install -Dm644 "LICENSE-APACHE-$pkgver"   "$pkgdir/usr/share/licenses/$pkgname/LICENSE-APACHE"
    install -Dm644 "README-$pkgver.md"        "$pkgdir/usr/share/doc/$pkgname/README.md"
}
