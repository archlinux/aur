# john git@johne.lanlabs.org
pkgname=hermes-agent-hardening
pkgver=0.1.11
pkgrel=1
pkgdesc="System hardening for Hermes Agent instances"
arch=('any')
url="https://aur.archlinux.org/packages/hermes-agent-hardening"
license=('GPL-3.0-or-later')
depends=('hermes-agent' 'apparmor' 'sudo' 'python')
checkdepends=('shellcheck' 'apparmor')
backup=(
    'etc/hermes-agent-hardening/default.conf'
)
install=${pkgname}.install
source=(
    'hermes-gateway@.service'
    '70-usermanager.conf'
    'hermes-dashboard@.service'
    'hermes-logs'
    'hermes-instance'
    'hermes-hardening-config'
    'hermes-agent-hardening.apparmor.tmpl'
    'default.conf'
    'README.md'
)
sha256sums=('067eae12f1b9fd0ec6920210d547ee7756344e82be8818852bde7f56144e4f00'
            '5834b2c66d2229f6b6012cf73c3772817edad817e09d6086d1466835993902d3'
            'e03d3e25e18a6dbff50161131cae68c2c66970b33257595593da795a6110af77'
            'ad5325226cb7ce8f6d69ad73bd6a8c364e7698d79514640eac5ff84a1b1b9106'
            '427e356435519a56358096d1819196c54c512d32f5c025e3fa1744b9cccede0a'
            'acfbdd25d8d989c85c40d0a9289e2b23efbfe7b00f38b0de35dcbddea5e8577a'
            'b0ceabe183c6380dcd9d46348fe061864b3de5733cc54a8413123aae599a445a'
            'a19d914cfe0ee5ae6d1e44fc7d56bb9ac0af4abe5f3c7e6dd933a48527422465'
            '40e7feee78aa34f565af3b109b628755e1742e6db407e7b738d63ead8ba1d1a6')
options=('!debug' '!strip')

check() {
    bash -n hermes-instance
    bash -n hermes-logs
    shellcheck hermes-instance hermes-logs

    python -m py_compile hermes-hardening-config
    python hermes-hardening-config --check-config

    local apparmor_tmp profile mode_flags
    apparmor_tmp=$(mktemp -d)
    profile=$(<hermes-agent-hardening.apparmor.tmpl)
    profile=${profile//\$INSTANCE/test}
    profile=${profile//\$EXTRA_RULES/}
    for mode_flags in '' ',complain'; do
        printf '%s\n' "${profile//\$MODE_FLAGS/$mode_flags}" \
            > "$apparmor_tmp/profile"
        if ! apparmor_parser -Q "$apparmor_tmp/profile"; then
            rm -rf "$apparmor_tmp"
            return 1
        fi
    done
    rm -rf "$apparmor_tmp"
    echo "AppArmor template syntax: OK"

    if command -v systemd-analyze &>/dev/null; then
        systemd-analyze verify 'hermes-gateway@.service' 2>/dev/null || \
            echo "WARNING: unit verify failed (expected in build chroot)"
        systemd-analyze verify 'hermes-dashboard@.service' 2>/dev/null || \
            echo "WARNING: unit verify failed (expected in build chroot)"
    fi
}

package() {
    # Template units to /usr/lib (package-owned, not site-specific)
    install -Dm644 'hermes-gateway@.service' \
        "$pkgdir/usr/lib/systemd/system/hermes-gateway@.service"
    install -Dm644 '70-usermanager.conf' \
        "$pkgdir/usr/lib/systemd/system/hermes-gateway@.service.d/70-usermanager.conf"
    install -Dm644 'hermes-dashboard@.service' \
        "$pkgdir/usr/lib/systemd/user/hermes-dashboard@.service"

    # Log helper
    install -Dm755 hermes-logs \
        "$pkgdir/usr/bin/hermes-logs"

    # Instance management
    install -Dm755 hermes-instance \
        "$pkgdir/usr/bin/hermes-instance"
    install -Dm755 hermes-hardening-config \
        "$pkgdir/usr/share/hermes-agent-hardening/hermes-hardening-config"
    install -Dm644 'hermes-agent-hardening.apparmor.tmpl' \
        "$pkgdir/usr/share/hermes-agent-hardening/hermes-agent-hardening.apparmor.tmpl"

    # Default config (preserved on upgrade via backup=())
    install -Dm644 default.conf \
        "$pkgdir/etc/hermes-agent-hardening/default.conf"

    install -Dm644 README.md \
        "$pkgdir/usr/share/doc/$pkgname/README.md"

    # Per-instance credentials (generated locally, never packaged)
    install -dm700 \
        "$pkgdir/etc/hermes-agent-hardening/credentials"
}
