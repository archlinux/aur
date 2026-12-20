# Maintainer: kay-ws <a3.works@gmail.com>
pkgname=bcon
pkgver=1.11.0
pkgrel=1
pkgdesc="GPU-accelerated terminal emulator for Linux console (DRM/KMS)"
arch=('x86_64')
url="https://github.com/sanohiro/bcon"
license=('MIT')
backup=('etc/bcon/config.toml')

# Disable LTO: the libseat crate compiles log_handler.c via cc, and
# -flto=auto from CFLAGS makes the resulting archive symbols unresolvable
# to rust-lld at link time (undefined reference to
# init_preformatted_log_handler). The Arch convention is options=(!lto).
#
# Disable debug split: `cargo --release` ships no debug info by default,
# so the auto-generated bcon-debug package would be empty.
options=(!lto !debug)

depends=(
    'libdrm'
    'mesa'
    'libxkbcommon'
    'libinput'
    'freetype2'
    'fontconfig'
    'seatd'
    # NOTE: dbus is not linked directly — zbus provides its own protocol
    # implementation. dbus-daemon is only needed via the optional fcitx5
    # IME path, which optdepends 'fcitx5' will pull in transitively.
)

makedepends=(
    'rust'
    'cmake'
    'clang'
    'pkgconf'
)

optdepends=(
    'fcitx5: Japanese input method support via D-Bus'
    'noto-fonts-cjk: CJK text rendering'
    'noto-fonts-emoji: color emoji rendering'
)

source=("bcon-${pkgver}.tar.gz::https://github.com/sanohiro/bcon/archive/refs/tags/v${pkgver}.tar.gz"
        "bcon-default.toml")
sha256sums=('1217f36f5016339a62fdf351f8e29cab1da18a1d1c7e4ad678c7a700b8969b45'
            '4672ca362d7c792ddc37aaae33d1c29459bbb371eb88d67d368d0e9cebc06c43')

prepare() {
    cd "$srcdir/bcon-$pkgver"
    # bcon-session also named /usr/local/bin/bcon up to 1.7.1 (upstream
    # switched to a sibling path in 1.8.0); keep it in the list so a
    # regression cannot ship a broken desktop session again.
    sed -i 's|/usr/local/bin/|/usr/bin/|g' bcon-session bcon.desktop bcon@.service
}

build() {
    cd "$srcdir/bcon-$pkgver"
    cargo build --release --locked
}

check() {
    cd "$srcdir/bcon-$pkgver"
    # Drift guard: regenerate the default template from the just-built
    # binary and diff against the shipped bcon-default.toml. If upstream
    # changes Config::default_template() output, we must refresh our
    # shipped reference; otherwise users on fresh install get a stale
    # default that won't round-trip through the runtime.
    #
    # Normalization (1.4.0-2): bcon's Config::default_template() includes
    # two kinds of environment-dependent content that we must strip before
    # diffing:
    #   1. "# Config path: <abs>" header line (path-dependent, only present
    #      in the runtime output).
    #   2. [font] section body: Config::default_template() queries
    #      fontconfig at template-generation time, so detected fonts vary
    #      by host (build machine vs end-user machine vs CI chroot). We
    #      keep the "[font]" heading and strip its body in both files.
    #      The body ends at the first blank line (1.6.1-1): [font] is the
    #      last live section, so ending it only at the next "[" heading
    #      dropped every commented section after it from the comparison.
    rm -f "$srcdir/bcon-default-runtime.toml"
    ./target/release/bcon --init-config="$srcdir/bcon-default-runtime.toml" 2>/dev/null

    local _norm_runtime _norm_canonical
    _norm_runtime=$(mktemp)
    _norm_canonical=$(mktemp)

    _bcon_normalize() {
        awk '
            /^# Config path: / { next }
            /^\[font\]$/      { in_font = 1; print; next }
            /^$/ && in_font   { in_font = 0; print; next }
            /^\[/ && in_font  { in_font = 0; print; next }
            in_font           { next }
                              { print }
        ' "$1"
    }
    _bcon_normalize "$srcdir/bcon-default-runtime.toml" > "$_norm_runtime"
    _bcon_normalize "$srcdir/bcon-default.toml"         > "$_norm_canonical"

    if ! diff -q "$_norm_canonical" "$_norm_runtime" > /dev/null; then
        echo "ERROR: shipped bcon-default.toml drifted from runtime template" >&2
        echo "--- shipped (bcon-default.toml, normalized)" >&2
        echo "+++ runtime (bcon --init-config, normalized)" >&2
        diff "$_norm_canonical" "$_norm_runtime" | head -50 >&2
        rm -f "$_norm_runtime" "$_norm_canonical"
        return 1
    fi
    rm -f "$_norm_runtime" "$_norm_canonical"
    echo "Drift guard: bcon-default.toml matches runtime template (path header + [font] section normalized)"
}

package() {
    cd "$srcdir/bcon-$pkgver"
    install -Dm755 target/release/bcon   "$pkgdir/usr/bin/bcon"
    install -Dm755 bcon-session          "$pkgdir/usr/bin/bcon-session"
    install -Dm644 bcon@.service         "$pkgdir/usr/lib/systemd/system/bcon@.service"
    # 1.10.0: bcon@.service names this unit in OnFailure= to bring the
    # native VT login back once bcon exhausts its start limit.
    install -Dm644 bcon-recovery@.service "$pkgdir/usr/lib/systemd/system/bcon-recovery@.service"
    install -Dm644 bcon.desktop          "$pkgdir/usr/share/xsessions/bcon.desktop"
    install -Dm644 LICENSE               "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 "$srcdir/bcon-default.toml" "$pkgdir/etc/bcon/config.toml"
}
