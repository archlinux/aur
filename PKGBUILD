# macfand PKGBUILD
#
# Maintainer: Aaron Blakely <aaron@ephasic.org>
pkgname=macfand-git
_pkgname=macfand
pkgver=2.0.0.r389.7cb75bb
pkgrel=1
pkgdesc="Mac fan control daemon"
arch=(x86_64 i686)
url="https://github.com/ablakely/${_pkgname}.git"
license=('MIT')
depends=(libconfig libsystemd)
optdepends=('polkit: authorize thermal profile changes over D-Bus')
makedepends=(git make)
provides=("${_pkgname}")
conflicts=("${_pkgname}")
source=("git+$url")
options=(!debug strip)
backup=('etc/macfand.conf')
md5sums=('SKIP')

pkgver() {
    cd "$srcdir/${_pkgname}"
    local version
    version=$(sed -n 's/^VERSION = //p' Makefile)
    [ -n "$version" ] || return 1
    printf "%s.r%s.%s" "$version" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

build() {
    cd "$srcdir/${_pkgname}"
    make
}

package() {
    cd "$srcdir/${_pkgname}"

    # Install main binary
    install -Dm755 macfand "$pkgdir/usr/bin/macfand"

    # Install config
    install -Dm644 macfand.conf "$pkgdir/etc/macfand.conf"

    # Install docs & license
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
    install -Dm644 ROADMAP.md "$pkgdir/usr/share/doc/$pkgname/ROADMAP.md"
    install -Dm644 CHANGELOG.md "$pkgdir/usr/share/doc/$pkgname/CHANGELOG.md"
    install -Dm644 docs/release-2.0.0.md "$pkgdir/usr/share/doc/$pkgname/docs/release-2.0.0.md"
    install -Dm644 docs/macpro6-1-idle-qualification-2026-12-28.md "$pkgdir/usr/share/doc/$pkgname/docs/macpro6-1-idle-qualification-2026-12-28.md"
    install -Dm644 docs/safety-failure-modes.md \
        "$pkgdir/usr/share/doc/$pkgname/docs/safety-failure-modes.md"
    install -Dm644 docs/dbus-interface.md \
        "$pkgdir/usr/share/doc/$pkgname/docs/dbus-interface.md"
    install -Dm644 docs/physical-qualification.md \
        "$pkgdir/usr/share/doc/$pkgname/docs/physical-qualification.md"
    install -Dm644 docs/maccontrol-integration.md \
        "$pkgdir/usr/share/doc/$pkgname/docs/maccontrol-integration.md"
    install -Dm644 docs/package-repository-plan.md \
        "$pkgdir/usr/share/doc/$pkgname/docs/package-repository-plan.md"
    install -Dm644 docs/maintenance.md \
        "$pkgdir/usr/share/doc/$pkgname/docs/maintenance.md"
    install -Dm644 macfand.1 "$pkgdir/usr/share/man/man1/macfand.1"
    install -Dm644 data/org.maccontrol.macfand.policy \
        "$pkgdir/usr/share/polkit-1/actions/org.maccontrol.macfand.policy"
    install -Dm644 data/org.maccontrol.Macfand1.conf \
        "$pkgdir/usr/share/dbus-1/system.d/org.maccontrol.Macfand1.conf"

    # Generate the unit directly in the package root; do not leave generated
    # build artifacts in the source checkout.
    install -d "$pkgdir/usr/lib/systemd/system"
    PREFIX=/usr sh ./macfand.service.gen > \
        "$pkgdir/usr/lib/systemd/system/macfand.service"
    chmod 644 "$pkgdir/usr/lib/systemd/system/macfand.service"
    install -d "$pkgdir/usr/share/macfand/machines"
    cp -a machines/. "$pkgdir/usr/share/macfand/machines/"
}

