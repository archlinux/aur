# Maintainer: John Mylchreest <jmylchreest@gmail.com>
#
# AUR VCS package: rosec-uhid-git
#
# Builds the rosec-uhid broker from source (latest git HEAD) — the privileged,
# disposable half of rosec's FIDO2 / WebAuthn virtual authenticator. Install
# this only if you want rosec to serve passkeys to browsers as a security key.
#
# The broker is standalone: it does not depend on rosec at runtime (rosecd
# connects to *it*). rosec lists this in its optdepends.
#
# At build time, pkgver() overrides the static version with the actual
# git-derived version.

pkgname=rosec-uhid-git
pkgver=0.2.5dev4
pkgrel=1
pkgdesc='Privileged broker for the rosec FIDO2 and WebAuthn virtual authenticator'
arch=('x86_64' 'aarch64')
url="https://github.com/jmylchreest/rosec"
license=('MIT')
# See PKGBUILD-git: makepkg's -flto=auto produces GCC LTO IR that rust-lld
# cannot link; Rust does its own LTO via the release profile.
options=(!lto)
optdepends=(
    'rosec: the Secret Service daemon that drives the virtual authenticator'
)
makedepends=(
    'git'
    'rust'
    'cargo'
)
provides=('rosec-uhid')
conflicts=('rosec-uhid' 'rosec-uhid-bin')
install=rosec-uhid.install

_helper=02e753e54d6c8b2fce4905083af46950d1a94aaf
source=(
    "rosec-uhid-git::git+https://github.com/jmylchreest/rosec.git"
    "git-version-$_helper.sh::https://raw.githubusercontent.com/jmylchreest/gha/$_helper/git-version.sh"
)
sha256sums=(
    'SKIP'
    '9b23d77c6f20a07af22c419854b981388ade609d7da4ed496c264e61b2d272ab'
)

pkgver() {
    source "$srcdir/git-version-$_helper.sh" || return 1
    arch_pkgver "$srcdir/${pkgname}"
}

prepare() {
    cd "${srcdir}/${pkgname}"
    cargo fetch --locked 2>/dev/null || cargo fetch
}

build() {
    cd "${srcdir}/${pkgname}"
    cargo build --release --locked --bin rosec-uhid 2>/dev/null || \
    cargo build --release          --bin rosec-uhid
}

check() {
    cd "${srcdir}/${pkgname}"
    cargo test --release --locked -p rosec-uhid 2>/dev/null || \
    cargo test --release          -p rosec-uhid
}

package() {
    cd "${srcdir}/${pkgname}"

    # The privileged broker binary
    install -Dm755 target/release/rosec-uhid \
        "${pkgdir}/usr/bin/rosec-uhid"

    # Socket-activated system service (not enabled by default — see the
    # post-install message)
    install -Dm644 contrib/uhid/rosec-uhid.socket \
        "${pkgdir}/usr/lib/systemd/system/rosec-uhid.socket"
    install -Dm644 contrib/uhid/rosec-uhid.service \
        "${pkgdir}/usr/lib/systemd/system/rosec-uhid.service"

    # Load the uhid module at boot so /dev/uhid exists (the broker's hardened
    # unit cannot modprobe it itself)
    install -Dm644 contrib/uhid/modules-load.conf \
        "${pkgdir}/usr/lib/modules-load.d/rosec-uhid.conf"

    # Keep the seat-scoped uaccess ACL off the virtual authenticator node so a
    # second local user cannot reach it (the broker owns it per-uid instead)
    install -Dm644 contrib/uhid/69-rosec-uhid.rules \
        "${pkgdir}/usr/lib/udev/rules.d/69-rosec-uhid.rules"

    # License
    install -Dm644 LICENSE \
        "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
