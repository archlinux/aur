# Maintainer: icyleaf <icyleaf.cn at gmail dot com>

pkgname=omawarden-git
pkgver=0.20.0.r282.ge20c0ca
pkgrel=1
pkgdesc="High-performance Bitwarden CLI and resident daemon (VCS build from develop branch)"
arch=('x86_64' 'aarch64')
url="https://github.com/omawarden/omawarden"
license=('MIT')
depends=('libsecret' 'wl-clipboard')
makedepends=('cargo' 'git')
optdepends=('libfido2: WebAuthn / Passkey / FIDO2 security key support')
provides=('omawarden' 'omawarden-bin')
conflicts=('omawarden' 'omawarden-bin')
options=('!lto')
install='omawarden-policy.install'
source=("omawarden::git+https://github.com/omawarden/omawarden.git#branch=develop" "omawarden-policy.install")
sha256sums=('SKIP' 'SKIP')

pkgver() {
    cd "${srcdir}/omawarden"
    _ver=$(grep '^version = ' Cargo.toml | head -n 1 | cut -d'"' -f2 | cut -d'-' -f1)
    _rev=$(git rev-list --count HEAD)
    _hash=$(git rev-parse --short=7 HEAD)
    printf "%s.r%s.g%s" "$_ver" "$_rev" "$_hash"
}

build() {
    cd "${srcdir}/omawarden"
    # No vendor directory exists, so --frozen (offline) cannot resolve
    # the registry. Fetch with the committed lock file, then build.
    cargo fetch --locked
    cargo build --locked --release --bin omawarden
}

package() {
    cd "${srcdir}/omawarden"
    install -Dm755 target/release/omawarden "${pkgdir}/usr/bin/omawarden"
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 packaging/org.omarchy.plugin.icyleaf.omarchy-bitwarden.policy "${pkgdir}/usr/share/polkit-1/actions/org.omarchy.plugin.icyleaf.omarchy-bitwarden.policy"
}
