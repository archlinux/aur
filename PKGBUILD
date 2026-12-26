# Maintainer: John Mylchreest <jmylchreest@gmail.com>
#
# AUR VCS package: rosec-git
#
# Builds rosec and all WASM providers from source (latest git HEAD).
# rosec is a multi-provider Secret Service daemon: local encrypted vaults,
# Bitwarden (PM and SM), Proton Pass, KeePassXC, GNOME Keyring, and custom WASM plugins. It includes
# an SSH agent with FUSE-mounted key files and PAM auto-unlock support.
#
# At build time, pkgver() overrides the static version with the actual
# git-derived version.

pkgname=rosec-git
pkgver=0.2.5dev4
pkgrel=1
pkgdesc='Secret Service daemon with multiple providers, SSH agent, FUSE mount and PAM unlock'
arch=('x86_64' 'aarch64')
url="https://github.com/jmylchreest/rosec"
backup=('etc/pam.d/rosec-enroll')
license=('MIT' 'GPL-3.0-or-later')
# Disable GCC LTO: makepkg appends -flto=auto to CFLAGS which produces
# GCC LTO IR in vendored C static libs (zstd, ittapi, wasmtime helpers).
# rust-lld cannot link GCC LTO objects, causing undefined symbol errors.
# Rust has its own LTO via codegen-units/lto profile settings.
options=(!lto)
depends=('dbus' 'pam')
makedepends=(
    'git'
    'rust'
    'cargo'
    'pkg-config'
    'python'
    'dbus'
    'pam'
)
optdepends=(
    'libfido2: unlock vaults and offline snapshots with a USB security key'
    'fuse3: SSH key FUSE filesystem at $XDG_RUNTIME_DIR/rosec/ssh'
    'openssh: SSH agent support'
    'libnotify: desktop notifications on lock/unlock'
    'rosec-uhid-bin: FIDO2/WebAuthn virtual authenticator (serve passkeys to browsers)'
)
provides=(
    "rosec=${pkgver}"
    'org.freedesktop.secrets'
    'rosec-provider-bitwarden-pm'
    'rosec-provider-bitwarden-sm'
    'rosec-provider-gnome-keyring'
    'rosec-provider-keepassxc-file'
    'rosec-provider-protonpass'
)
conflicts=(
    'rosec'
    'rosec-bin'
    'rosec-provider-bitwarden-pm'
    'rosec-provider-bitwarden-pm-bin'
    'rosec-provider-bitwarden-pm-git'
    'rosec-provider-bitwarden-sm'
    'rosec-provider-bitwarden-sm-bin'
    'rosec-provider-bitwarden-sm-git'
    'rosec-provider-gnome-keyring'
    'rosec-provider-gnome-keyring-bin'
    'rosec-provider-gnome-keyring-git'
    'rosec-provider-keepassxc-file'
    'rosec-provider-keepassxc-file-bin'
    'rosec-provider-keepassxc-file-git'
    'rosec-provider-protonpass'
    'rosec-provider-protonpass-bin'
    'rosec-provider-protonpass-git'
)
install=rosec.install

_helper=02e753e54d6c8b2fce4905083af46950d1a94aaf
source=(
    "${pkgname}::git+https://github.com/jmylchreest/rosec.git"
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

    # Ensure the WASM target is available for provider builds
    rustup target add wasm32-wasip1

    # Fetch workspace dependencies
    cargo fetch --locked 2>/dev/null || cargo fetch

    # Fetch dependencies for the out-of-workspace WASM guest crates
    cd "${srcdir}/${pkgname}/rosec-bitwarden-pm"
    cargo fetch --locked 2>/dev/null || cargo fetch

    cd "${srcdir}/${pkgname}/rosec-bitwarden-sm"
    cargo fetch --locked 2>/dev/null || cargo fetch

    cd "${srcdir}/${pkgname}/rosec-gnome-keyring"
    cargo fetch --locked 2>/dev/null || cargo fetch

    cd "${srcdir}/${pkgname}/rosec-keepassxc-file"
    cargo fetch --locked 2>/dev/null || cargo fetch

    cd "${srcdir}/${pkgname}/rosec-protonpass"
    cargo fetch --locked
}

# makepkg's CPU tuning applies to native binaries, not portable WASM guests.
# A subshell keeps the original flags intact for subsequent native/PAM builds.
_build_wasm() (
    export RUSTFLAGS= CARGO_ENCODED_RUSTFLAGS=
    export CFLAGS= CXXFLAGS= CPPFLAGS= LDFLAGS=
    cargo build --target wasm32-wasip1 --release --locked
)

build() {
    # Production guests only; never enable the test-http fixture feature.
    local crate
    for crate in rosec-bitwarden-pm rosec-bitwarden-sm rosec-gnome-keyring rosec-keepassxc-file rosec-protonpass; do
        (
            cd "${srcdir}/${pkgname}/${crate}"
            _build_wasm
        ) || return
    done

    # Bind the host to the exact installed bytes; no private key or global
    # wasm_verify=disabled setting is needed for this source-built package.
    cd "${srcdir}/${pkgname}"
    local bundles=() crate wasm
    for crate in rosec-bitwarden-pm rosec-bitwarden-sm rosec-gnome-keyring rosec-keepassxc-file rosec-protonpass; do
        wasm="${crate//-/_}.wasm"
        bundles+=(--bundle "${crate}/target/wasm32-wasip1/release/${wasm}"
            "${crate}/${wasm}.policy.toml" "/usr/lib/rosec/providers/${wasm}")
    done
    cargo run --quiet --locked --target host-tuple -p rosec-tools --no-default-features --bin rosec-package-wasm -- manifest "${bundles[@]}" > "${srcdir}/packaged-providers.json"
    export ROSEC_PACKAGED_PROVIDERS="${srcdir}/packaged-providers.json"
    cargo build --release --locked --bin rosecd --bin rosec --bin rosec-prompt --bin rosec-pam-unlock

    make -C contrib/pam
}

check() {
    cd "${srcdir}/${pkgname}"
    export ROSEC_PACKAGED_PROVIDERS="${srcdir}/packaged-providers.json"
    local -a excluded_crates=(
        rosec-uhid # AUR: rosec-uhid-git, rosec-uhid-bin
    )
    local -a exclude_args=()
    local crate
    for crate in "${excluded_crates[@]}"; do
        exclude_args+=(--exclude "$crate")
    done
    dbus-run-session -- cargo test --release --locked --workspace "${exclude_args[@]}"
}

package() {
    cd "${srcdir}/${pkgname}"

    # Binaries
    install -Dm755 target/release/rosecd        "${pkgdir}/usr/bin/rosecd"
    install -Dm755 target/release/rosec         "${pkgdir}/usr/bin/rosec"
    install -Dm755 target/release/rosec-prompt  "${pkgdir}/usr/bin/rosec-prompt"

    # PAM helper binary — talks to rosecd over D-Bus to unlock providers
    install -Dm755 target/release/rosec-pam-unlock \
        "${pkgdir}/usr/lib/rosec/rosec-pam-unlock"

    # PAM module (native .so — stashes password in auth, forks helper in session)
    install -Dm755 contrib/pam/pam_rosec.so \
        "${pkgdir}/usr/lib/security/pam_rosec.so"

    make -C contrib/pam DESTDIR="${pkgdir}" install-identity install-enrollment

    # PAM config snippet (include from /etc/pam.d/system-local-login or screen locker)
    install -Dm644 contrib/pam/rosec \
        "${pkgdir}/etc/pam.d/rosec"

    # WASM providers — built from source, bundled in the single package.
    # Each provider also installs its .wasm.policy.toml sidecar, which is
    # mandatory under all wasm_verify modes (disabled mode only skips the
    # cryptographic check, not the declarative policy). The host embeds hashes
    # of these exact bytes and install paths; wasm_verify stays required.
    # Do not transform WASM/policy files after generating the manifest.
    install -Dm644 rosec-bitwarden-pm/target/wasm32-wasip1/release/rosec_bitwarden_pm.wasm \
        "${pkgdir}/usr/lib/rosec/providers/rosec_bitwarden_pm.wasm"
    install -Dm644 rosec-bitwarden-pm/rosec_bitwarden_pm.wasm.policy.toml \
        "${pkgdir}/usr/lib/rosec/providers/rosec_bitwarden_pm.wasm.policy.toml"
    install -Dm644 rosec-bitwarden-sm/target/wasm32-wasip1/release/rosec_bitwarden_sm.wasm \
        "${pkgdir}/usr/lib/rosec/providers/rosec_bitwarden_sm.wasm"
    install -Dm644 rosec-bitwarden-sm/rosec_bitwarden_sm.wasm.policy.toml \
        "${pkgdir}/usr/lib/rosec/providers/rosec_bitwarden_sm.wasm.policy.toml"
    install -Dm644 rosec-gnome-keyring/target/wasm32-wasip1/release/rosec_gnome_keyring.wasm \
        "${pkgdir}/usr/lib/rosec/providers/rosec_gnome_keyring.wasm"
    install -Dm644 rosec-gnome-keyring/rosec_gnome_keyring.wasm.policy.toml \
        "${pkgdir}/usr/lib/rosec/providers/rosec_gnome_keyring.wasm.policy.toml"
    install -Dm644 rosec-keepassxc-file/target/wasm32-wasip1/release/rosec_keepassxc_file.wasm \
        "${pkgdir}/usr/lib/rosec/providers/rosec_keepassxc_file.wasm"
    install -Dm644 rosec-keepassxc-file/rosec_keepassxc_file.wasm.policy.toml \
        "${pkgdir}/usr/lib/rosec/providers/rosec_keepassxc_file.wasm.policy.toml"
    install -Dm644 rosec-protonpass/target/wasm32-wasip1/release/rosec_protonpass.wasm \
        "${pkgdir}/usr/lib/rosec/providers/rosec_protonpass.wasm"
    install -Dm644 rosec-protonpass/rosec_protonpass.wasm.policy.toml \
        "${pkgdir}/usr/lib/rosec/providers/rosec_protonpass.wasm.policy.toml"
    python contrib/protonpass-notices.py "${pkgdir}/usr/share/licenses/${pkgname}/protonpass"

    # Service activation files are generated at runtime by `rosec enable`
    # with the correct binary paths — no static copies shipped.

    # Shell completions
    install -Dm644 contrib/bash/rosec.bash \
        "${pkgdir}/usr/share/bash-completion/completions/rosec"
    install -Dm644 contrib/zsh/_rosec \
        "${pkgdir}/usr/share/zsh/site-functions/_rosec"

    # Docs
    install -Dm644 README.md \
        "${pkgdir}/usr/share/doc/rosec/README.md"

    # License
    install -Dm644 LICENSE \
        "${pkgdir}/usr/share/licenses/rosec/LICENSE"
}
