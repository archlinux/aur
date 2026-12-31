pkgname=v2ray-rs-bin
_pkgname=v2ray-rs
pkgver=0.24.0
pkgrel=1
pkgdesc="Linux desktop GUI for v2ray/xray/sing-box proxy management (prebuilt)"
arch=('x86_64')
url="https://github.com/victorzhuk/v2ray-rs"
license=('Apache-2.0')
depends=('libxcb' 'libxkbcommon' 'libxkbcommon-x11' 'fontconfig' 'ttf-dejavu' 'dbus' 'libcap')
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
optdepends=(
    'v2ray: V2Ray proxy backend'
    'xray: Xray proxy backend'
    'sing-box: sing-box proxy backend'
    'polkit: one-time TUN privilege grant via pkexec'
)
install=v2ray-rs.install
source=("$pkgname-$pkgver.tar.gz::$url/releases/download/v$pkgver/v2ray-rs-$CARCH-linux.tar.gz")
sha256sums=('4a59f242d8c6eabe78699bb8ad3f6aef049c1d85b9cd47cd81b7ae8616132ba6')

package() {
    cd "$_pkgname-$pkgver-$CARCH-linux"

    install -Dm755 "bin/v2ray-rs" "$pkgdir/usr/bin/v2ray-rs"
    install -Dm755 "bin/v2ray-rsd" "$pkgdir/usr/bin/v2ray-rsd"
    install -Dm755 "bin/v2ray-rsctl" "$pkgdir/usr/bin/v2ray-rsctl"
    # Service files ship disabled by default; the install hook prints the opt-in steps.
    install -Dm644 "share/v2ray-rs/services/systemd/v2ray-rsd.service" "$pkgdir/usr/lib/systemd/system/v2ray-rsd.service"
    install -Dm644 "share/v2ray-rs/services/systemd/v2ray-rsd.user.service" "$pkgdir/usr/lib/systemd/user/v2ray-rsd.service"
    install -Dm644 "share/v2ray-rs/services/sysusers/v2ray-rs.conf" "$pkgdir/usr/lib/sysusers.d/v2ray-rs.conf"
    install -Dm644 "share/v2ray-rs/services/tmpfiles/v2ray-rs.conf" "$pkgdir/usr/lib/tmpfiles.d/v2ray-rs.conf"
    # Privileged helpers. The install hook creates the `v2ray-rs` group,
    # restricts these to it (netctl 0750 + cap_net_admin, antidpi 0750 +
    # cap_net_admin,cap_net_raw, run 4750 setuid), and creates the bypass user.
    # Modes here are the pre-hook defaults.
    install -Dm755 "bin/v2ray-rs-netctl" "$pkgdir/usr/bin/v2ray-rs-netctl"
    # Archives never carry the setuid bit: the install hook applies root:v2ray-rs
    # and 4750 after groupadd and useradd have created the group and bypass user.
    install -Dm755 "bin/v2ray-rs-run" "$pkgdir/usr/bin/v2ray-rs-run"
    # Anti-DPI engine (NFQUEUE desync strategies): the hook applies the
    # cap_net_admin,cap_net_raw file capabilities.
    install -Dm755 "bin/v2ray-rs-antidpi" "$pkgdir/usr/bin/v2ray-rs-antidpi"

    install -Dm644 "share/applications/com.github.v2ray-rs.desktop" \
        "$pkgdir/usr/share/applications/com.github.v2ray-rs.desktop"
    install -Dm644 "share/icons/hicolor/scalable/apps/com.github.v2ray-rs.svg" \
        "$pkgdir/usr/share/icons/hicolor/scalable/apps/com.github.v2ray-rs.svg"
    install -Dm644 "share/icons/hicolor/symbolic/apps/com.github.v2ray-rs-symbolic.svg" \
        "$pkgdir/usr/share/icons/hicolor/symbolic/apps/com.github.v2ray-rs-symbolic.svg"
    install -Dm644 "share/icons/hicolor/256x256/apps/com.github.v2ray-rs.png" \
        "$pkgdir/usr/share/icons/hicolor/256x256/apps/com.github.v2ray-rs.png"

    local lang
    for lang in en_US ru_RU; do
        install -Dm644 "share/locale/$lang/LC_MESSAGES/v2ray-rs.mo" \
            "$pkgdir/usr/share/locale/$lang/LC_MESSAGES/v2ray-rs.mo"
    done

    install -Dm644 "LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
