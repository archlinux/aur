# Maintainer: Jan Claußen <jan dot claussen10 at web dot de>

pkgname=rsetup
pkgver=0.4.29
pkgrel=2
pkgdesc="Radxa system setup utility (overlays, thermal governor, LEDs, users, on-boot config)"
arch=('any')
url="https://github.com/radxa-pkg/rsetup"
license=('GPL-3.0-or-later')
depends=('bash' 'librtui>=0.2.0' 'dtc' 'gptfdisk' 'jq' 'parted'
         'polkit' 'python' 'python-yaml' 'systemd')
makedepends=('git' 'go-md2man')
optdepends=('gstreamer: camera / video tests'
            'libgpiod: GPIO tools'
            'sudo: launching the TUI as a normal user over SSH')
install=rsetup.install
source=("git+https://github.com/radxa-pkg/rsetup.git#tag=${pkgver}")
sha256sums=('SKIP')

prepare() {
    cd "$pkgname"
    # services.json belongs to radxa-otgutils (not packaged for Arch); rsetup
    # already falls back to a built-in list, so just silence jq's error.
    sed -i 's|jq -er '\''\.\[\]'\'' /usr/share/radxa-otgutils/services.json|& 2>/dev/null|' \
        src/usr/lib/rsetup/tui/hardware/hardware.sh
}

build() {
    cd "$pkgname"
    # Upstream ships the man page as Markdown; Debian's build converts it.
    if [[ ! -f src/usr/share/man/man8/rsetup.8 && -f src/usr/share/man/man8/rsetup.8.md ]]; then
        go-md2man -in src/usr/share/man/man8/rsetup.8.md -out src/usr/share/man/man8/rsetup.8
    fi
}

package() {
    cd "$pkgname"

    install -Dm755 src/usr/bin/rsetup "$pkgdir/usr/bin/rsetup"
    install -d "$pkgdir/usr/lib" "$pkgdir/usr/share"
    cp -r --no-preserve=ownership src/usr/lib/rsetup "$pkgdir/usr/lib/"
    cp -r --no-preserve=ownership src/usr/share/applications src/usr/share/bash-completion "$pkgdir/usr/share/"
    [[ -f src/usr/share/man/man8/rsetup.8 ]] && \
        install -Dm644 src/usr/share/man/man8/rsetup.8 "$pkgdir/usr/share/man/man8/rsetup.8"

    # On-boot service and helper units (from debian/)
    install -Dm644 debian/rsetup.service \
        "$pkgdir/usr/lib/systemd/system/rsetup.service"
    install -Dm644 debian/rsetup.rsetup-hciattach@.service \
        "$pkgdir/usr/lib/systemd/system/rsetup-hciattach@.service"
    install -Dm644 debian/rsetup.rsetup-aic8800-reset@.service \
        "$pkgdir/usr/lib/systemd/system/rsetup-aic8800-reset@.service"

    # Example/default config files (copied to /config and /boot on first install)
    install -d "$pkgdir/usr/share/doc/rsetup/examples"
    install -m644 config/config.txt config/hw_intfc.conf config/uEnv.txt \
        config/logo.bmp config/before.txt config/0*.conf \
        "$pkgdir/usr/share/doc/rsetup/examples/"

    find "$pkgdir" -name .gitignore -delete
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

