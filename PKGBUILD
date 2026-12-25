# Maintainer: Pando85 <pando855@gmail.com>

_pkgname=passless
pkgname="${_pkgname}"
pkgver=0.35.1
pkgrel=1
pkgdesc="Virtual FIDO2 device and client FIDO 2 utility. Passkeys made easy."
arch=('x86_64' 'aarch64')
url="https://github.com/pando85/passless"
license=('GPL')
install=passless.install
depends=('gcc-libs'
         'glibc'
         'systemd-libs'
         'tpm2-tss'
         'zlib')
makedepends=('cargo'
             'hidapi'
             'pkgconf'
             'git')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
# libgit2 is built from the sources bundled in the libgit2-sys crate, which needs a newer version than the one
# in the repositories. rust-lld cannot link C objects built with GCC LTO.
options=('!lto')
source=("git+$url.git#tag=v${pkgver}?signed"
        "passless.install")
validpgpkeys=('CD1DB60B2C8465FD50028EF6D381D73787B45B3E')
sha512sums=('SKIP'
            'SKIP')

prepare() {
    cd "$srcdir/passless"
    cargo fetch --locked --target "$CARCH-unknown-linux-gnu"
}

build() {
    cd "$srcdir/passless"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    export HIDAPI_SYS_USE_PKG_CONFIG=1
    export HIDAPI_LIBRARIES=hidapi-hidraw
    export RUSTFLAGS="-C link-arg=-lhidapi-hidraw"
    cargo build --frozen --release --all-features
}

check() {
    cd "$srcdir/passless"
    export RUSTUP_TOOLCHAIN=stable
    # Package checks run on the user's build host. Do not execute integration
    # targets or host-sensitive validation that can spawn external processes,
    # use DBus/system users, or interact with TPM/emulator state. Keep this in
    # sync with the safe subset in tools/agent-validation/test-deterministic.sh, which also runs the
    # tests that need swtpm.
    cargo test --frozen --workspace --all-features --lib --bins -- \
        --skip agent::prompt::dbus_tests \
        --skip authenticator::pin_state_tests::a_blocked_tpm_pin_can_be_removed \
        --skip authenticator::pin_state_tests::the_tpm_state_is_followed_and_reset \
        --skip tpm_portable_missing_parent_errors \
        --skip agent::browser::tests::test_cdp_pipes_drop_closes_fds \
        --skip agent::browser::tests::test_child_in_separate_process_group \
        --skip agent::browser::tests::test_no_fd_leakage_to_child \
        --skip agent::browser::tests::test_concurrent_launch_and_revoke \
        --skip agent::browser::tests::test_manager_cleanup_detects_inode_change \
        --skip agent::runtime::tests \
        --skip agent::launcher::tests::test_spawn_principal_non_root_fails_closed \
        --skip commands::agent_admin::tests::auto_fails_when_no_agent_detected
}

package() {
    cd "$srcdir/passless"
    install -Dm0755 -t "$pkgdir/usr/bin/" "target/release/passless"
    install -Dm0755 -t "$pkgdir/usr/bin/" "target/release/passless-git-sync"
    install -Dm0755 -t "$pkgdir/usr/bin/" "target/release/sign-proxy"
    install -Dm0755 -t "$pkgdir/usr/bin/" "target/release/agent-prompt-probe"
    install -Dm0755 -t "$pkgdir/usr/bin/" "target/release/raa-gateway"

    # Install shell completions. Cargo >= 1.100 uses build/<pkg>/<hash>/out, older versions build/<pkg>-<hash>/out.
    local _completion_dir
    _completion_dir="$(find target/release/build -type d -path '*/passless-rs*/out/completions' -printf '%T@ %p\n' 2>/dev/null | sort -rn | head -n1 | cut -d' ' -f2-)"
    if [ -z "$_completion_dir" ]; then
        error "shell completions directory not found under target/release/build"
        return 1
    fi
    install -Dm0644 "${_completion_dir}/passless.bash" \
        "${pkgdir}/usr/share/bash-completion/completions/passless"
    install -Dm0644 "${_completion_dir}/passless.fish" \
        "${pkgdir}/usr/share/fish/vendor_completions.d/passless.fish"
    install -Dm0644 "${_completion_dir}/_passless" \
        "${pkgdir}/usr/share/zsh/site-functions/_passless"
    install -Dm0644 "${_completion_dir}/passless.elv" \
        "${pkgdir}/usr/share/elvish/lib/passless.elv"

    install -Dm0644 contrib/systemd/passless.service "$pkgdir/usr/lib/systemd/user/passless.service"
    install -Dm0644 contrib/udev/90-passless.rules "$pkgdir/usr/lib/udev/rules.d/90-passless.rules"
    install -Dm0644 contrib/sysusers.d/passless.conf "$pkgdir/usr/lib/sysusers.d/passless.conf"
    install -Dm0644 contrib/modules-load.d/fido.conf "$pkgdir/etc/modules-load.d/fido.conf"
}
