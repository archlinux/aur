# Maintainer: Ignacio Galmarino <igalmarino@gmail.com>
#
# Kept in Pila's repository (packaging/aur/pila-settings-git); the AUR
# repository is a copy of this file and its .SRCINFO (makepkg --printsrcinfo >
# .SRCINFO).
#
# pila-settings, Pila's settings app (settings/ in Pila's repository, a cargo
# workspace of its own): a package of its own, so that Pila itself doesn't
# pull in GTK. The files are scripts/install-paths' settings_files.

pkgname=pila-settings-git
# Epoch 1, as pila-desktop's: the three show one version (tests/packaging.rs).
epoch=1
pkgver=1.0.0beta.1.r2080.g3e9af00
pkgrel=1
pkgdesc="Pila's settings in a window: its config file, edited in place"
arch=(x86_64 aarch64)
url='https://github.com/igalmarino/pila'
license=(GPL-3.0-or-later)
# The libraries it links (readelf -d); xkeyboard-config for the list of
# keyboard layouts; pila checks each change (pila --check-config).
depends=(
    cairo
    glib2
    glibc
    gtk4
    libadwaita
    libgcc
    pango
    pila
    xkeyboard-config
)
makedepends=(cargo git pkgconf)
provides=(pila-settings)
conflicts=(pila-settings)
source=("pila::git+$url.git")
sha256sums=(SKIP)

pkgver() {
    cd pila
    # Without a pre-release's hyphen, which pkgver can't have: 1.0.0beta.1,
    # older than 1.0.0 to pacman.
    printf '%s.r%s.g%s' \
        "$(sed -n 's/^version = "\(.*\)"/\1/p' Cargo.toml | head -n1 | tr -d -)" \
        "$(git rev-list --count HEAD)" \
        "$(git rev-parse --short=7 HEAD)"
}

prepare() {
    cd pila
    export RUSTUP_TOOLCHAIN=stable
    local need have
    need="$(sed -n 's/^rust-version = "\(.*\)"/\1/p' settings/Cargo.toml)"
    have="$(cargo --version | cut -d' ' -f2)"
    if [[ "$(printf '%s\n' "$need" "$have" | sort -V | head -n1)" != "$need" ]]; then
        error 'pila-settings needs Rust %s or newer, found %s (with rustup: rustup update stable)' \
            "$need" "$have"
        return 1
    fi
    local target
    target="$(rustc -vV | sed -n 's/host: //p')"
    cargo fetch --locked --target "$target" --manifest-path settings/Cargo.toml
}

build() {
    cd pila
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=settings/target
    cargo build --frozen --release --manifest-path settings/Cargo.toml
}

# No check(): the tests hold the app to a pila built from the same commit,
# which CI does on every push to main.

package() {
    cd pila
    install -Dm755 settings/target/release/pila-settings "$pkgdir/usr/bin/pila-settings"
    install -Dm644 resources/settings/io.github.igalmarino.pila.Settings.desktop \
        -t "$pkgdir/usr/share/applications"
    install -Dm644 docs/pila-settings.1 -t "$pkgdir/usr/share/man/man1"
    install -Dm644 resources/licenses/pila-settings.txt \
        "$pkgdir/usr/share/licenses/pila-settings/third-party.txt"
}
