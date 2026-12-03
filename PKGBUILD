# Maintainer: va2bbw <antelaurijssen@gmail.com>

# Upstream switched from archived x0rro/xara to active fork Tom-Neverwinter/xara-streisand

pkgname=xara
pkgver=0.2.0
pkgrel=1
pkgdesc="A VARA-compatible HF/FM/SAT sound modem for Linux with a web UI (streisand fork)"
arch=('x86_64' 'aarch64')
url="https://github.com/Tom-Neverwinter/xara-streisand"
license=('MIT')
depends=('alsa-lib' 'libpulse')
makedepends=('cargo' 'pkgconf')

source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")

prepare() {
    cd "xara-streisand-$pkgver"

    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd "xara-streisand-$pkgver"

    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --frozen --release --workspace
}

package() {
    cd "xara-streisand-$pkgver"

    install -Dm755 target/release/xara \
            "$pkgdir/usr/bin/xara"

    install -Dm755 target/release/xara-monitor \
            "$pkgdir/usr/bin/xara-monitor"

    install -Dm644 LICENSE \
            "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

    install -Dm644 README.md \
            "$pkgdir/usr/share/doc/$pkgname/README.md"

    install -Dm644 dist/xara.conf.example \
            "$pkgdir/usr/share/doc/$pkgname/examples/xara.conf.example"

    install -Dm644 dist/systemd/xara.service \
            "$pkgdir/usr/lib/systemd/system/xara.service"

    install -Dm644 dist/systemd/xara@.service \
            "$pkgdir/usr/lib/systemd/system/xara@.service"

    install -Dm644 dist/sysusers.d/xara.conf \
            "$pkgdir/usr/lib/sysusers.d/xara.conf"

    install -Dm644 dist/udev/60-xara-ptt.rules \
            "$pkgdir/usr/lib/udev/rules.d/60-xara-ptt.rules"

    install -Dm644 dist/man/xara.1 \
            "$pkgdir/usr/share/man/man1/xara.1"

    install -Dm644 dist/man/xara-monitor.1 \
            "$pkgdir/usr/share/man/man1/xara-monitor.1"
}
sha256sums=('04660d16aea7ac4e595262be2c24f44ed99dd86b7d45d71007645b13bcba12dd')
