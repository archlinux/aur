# Maintainer: Joseph R. Quinn <quinn.josephr@protonmail.com>
pkgname=networkmanager-openvpn-sso
_srcname=network-manager-openvpn-sso
pkgver=0.4.0
pkgrel=1
pkgdesc="NetworkManager VPN plugin for OpenVPN with SSO/OAuth authentication"
arch=('x86_64')
url="https://github.com/quinnjr/network-manager-openvpn-sso"
license=('MIT')
depends=('networkmanager' 'openvpn' 'dbus' 'bash' 'libgcc' 'glibc')
makedepends=('cargo' 'cmake' 'extra-cmake-modules' 'qt6-base' 'networkmanager-qt' 'kio' 'ki18n' 'kcoreaddons')
optdepends=('plasma-nm: KDE Plasma network manager integration')
conflicts=('networkmanager-openvpn-sso-git')
# !lto: makepkg's -flto CFLAGS produce GCC bitcode objects for aws-lc's C code
# that rust's lld cannot link (undefined C symbols at link time)
options=('!lto' '!debug')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('b9cbb158a4c1b8025e82e9be28d0a5b6fe8e3730044d48aa6ad24780c421b701')

prepare() {
    cd "$_srcname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd "$_srcname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --frozen --release

    # Build the plasma-nm plugin when plasma-nm is installed
    if pkg-config --exists "KF6NetworkManagerQt" && [[ -f /usr/lib/libplasmanm_editor.so ]]; then
        cmake -B plasma-nm-plugin/build -S plasma-nm-plugin -DCMAKE_BUILD_TYPE=None
        cmake --build plasma-nm-plugin/build
    fi
}

check() {
    cd "$_srcname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo test --frozen
}

package() {
    cd "$_srcname-$pkgver"

    install -Dm755 "target/release/nm-openvpn-sso-service" \
        "$pkgdir/usr/lib/nm-openvpn-sso-service"
    install -Dm644 "data/nm-openvpn-sso-service.name" \
        "$pkgdir/usr/lib/NetworkManager/VPN/nm-openvpn-sso-service.name"
    install -Dm644 "data/org.freedesktop.NetworkManager.openvpn-sso.conf" \
        "$pkgdir/usr/share/dbus-1/system.d/nm-openvpn-sso-service.conf"
    install -Dm755 "data/vpn-sso-connect.sh" \
        "$pkgdir/usr/bin/vpn-sso-connect"
    install -Dm644 "data/vpn-sso-connect.desktop" \
        "$pkgdir/usr/share/applications/vpn-sso-connect.desktop"

    if [[ -f "plasma-nm-plugin/build/plasmanetworkmanagement_openvpnssoui.so" ]]; then
        install -Dm755 "plasma-nm-plugin/build/plasmanetworkmanagement_openvpnssoui.so" \
            "$pkgdir/usr/lib/qt6/plugins/plasma/network/vpn/plasmanetworkmanagement_openvpnssoui.so"
    fi

    install -Dm644 "LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
