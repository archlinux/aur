# Maintainer: Joshua Williams <jjoshau@pm.me>
#
# Upstream's prebuilt CamillaDSP release binary (ALSA/file/stdio backends; no
# PipeWire/PulseAudio/JACK -- use an ALSA loopback, see the packaged examples).
#
# Unlike the Raspberry-Pi-image layout upstream documents (/opt, ~/camilladsp,
# a system unit with a hardcoded User=), this installs to /usr/bin and ships a
# systemd *user* unit that keeps config in ~/.config/camilladsp and state/logs
# in ~/.local/state/camilladsp. See README.md.
#
# To bump: change pkgver, run `updpkgsums`, regenerate .SRCINFO.
#
pkgname=camilladsp-bin
pkgver=4.1.3
pkgrel=1
pkgdesc="IIR and FIR audio DSP engine for crossovers, room correction etc. (prebuilt, systemd user service)"
arch=('x86_64' 'aarch64')
url="https://github.com/HEnquist/camilladsp"
license=('GPL-3.0-only OR MPL-2.0')
depends=('alsa-lib' 'gcc-libs' 'glibc')
optdepends=('realtime-privileges: realtime scheduling for the user service'
            'camillagui-bin: web interface')
provides=("camilladsp=$pkgver")
conflicts=('camilladsp')
# Prebuilt upstream binary: leave it exactly as released.
options=(!strip !debug)
install="$pkgname.install"

_rel="$url/releases/download/v$pkgver"
_raw="https://raw.githubusercontent.com/HEnquist/camilladsp/v$pkgver"
source=("camilladsp.service"
        "realtime.conf"
        "wait-for-card.conf"
        "pipewire-sink.conf"
        "snd-aloop.conf"
        "README.md"
        "upstream-LICENSE_GPLv3-$pkgver.txt::$_raw/LICENSE_GLPv3.txt"
        "upstream-LICENSE_MPL2.0-$pkgver.txt::$_raw/LICENSE_MPL2.0.txt"
        "upstream-README-$pkgver.md::$_raw/README.md")
source_x86_64=("camilladsp-$pkgver-x86_64.tar.gz::$_rel/camilladsp-linux-amd64.tar.gz")
source_aarch64=("camilladsp-$pkgver-aarch64.tar.gz::$_rel/camilladsp-linux-aarch64.tar.gz")
sha256sums=('6216665251b89cd5fd268b19a423548b60196eeda152433b00a3a82856cea8e4'
            '657915278139e2e4c39b6f871cebba913b5cd31d549d128fb8402c91211b94f2'
            '778171c26317bcec79f8dfd17ee6922f6b00c1c7b5b983e526920d81e9c9e73b'
            '592a5f24d51cefe0b6fc7324762d6decc32860b7105251f63ac8f8807d06b4ec'
            '2a8e12c631009b2060ce9d0a791752969aae866e3074dcc7670b6728c0bea364'
            'f263d0eaef7a763981f769bf83ec7983ffc06d222c2b590d577d2c1457f68a96'
            '3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986'
            '86cf9656479f1edb82245b985f4a2cc0d503b945766ebeda4269c60b307699ae'
            '8645cf884279f839d85f49d131a613860c950a952a598c4cbc14500d07f6ccc9')
sha256sums_x86_64=('55f5ec2ed80fcc79a543672f9f89ace4557d290d80584ef31ee0442111bd0b11')
sha256sums_aarch64=('d9a17092923ebfe5d20a770c6b6a7eb2268f9700f999bf604b9db09f518aca5a')
noextract=("camilladsp-$pkgver-x86_64.tar.gz" "camilladsp-$pkgver-aarch64.tar.gz")

prepare() {
    # The tarball holds a single bare `camilladsp` file; extract into its own dir.
    mkdir -p "$srcdir/bin"
    bsdtar -xf "$srcdir/camilladsp-$pkgver-$CARCH.tar.gz" -C "$srcdir/bin"
}

package() {
    install -Dm755 "$srcdir/bin/camilladsp" "$pkgdir/usr/bin/camilladsp"
    install -Dm644 camilladsp.service -t "$pkgdir/usr/lib/systemd/user"

    install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
    install -Dm644 "upstream-README-$pkgver.md" "$pkgdir/usr/share/doc/$pkgname/UPSTREAM-README.md"
    install -Dm644 realtime.conf wait-for-card.conf pipewire-sink.conf snd-aloop.conf \
        -t "$pkgdir/usr/share/doc/$pkgname/examples"

    install -Dm644 "upstream-LICENSE_GPLv3-$pkgver.txt" "$pkgdir/usr/share/licenses/$pkgname/LICENSE_GPLv3.txt"
    install -Dm644 "upstream-LICENSE_MPL2.0-$pkgver.txt" "$pkgdir/usr/share/licenses/$pkgname/LICENSE_MPL2.0.txt"
}
