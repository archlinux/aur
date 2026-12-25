# Maintainer: Pranav Kannepalli <pranav.kannepalli@gmail.com>
pkgname=archductor
pkgver=1.0.10
pkgrel=1
pkgdesc="Archductor parallel coding-agent workflow tool built around Git worktrees"
arch=('x86_64')
url="https://github.com/perceo-ai/conductor-arch"
license=('Apache-2.0')
# Runtime shell-outs (git/gh/ssh), the sqlite lib the sidecars link, and what
# the Rune desktop app opens at runtime: Wayland or X11, the keyboard library,
# and the system libssl its updater checks signatures with.
depends=('git' 'github-cli' 'openssh' 'sqlite'
         'wayland' 'libxkbcommon' 'libxkbcommon-x11' 'libxcb' 'openssl')
# The sidecars and the desktop app are both Rust. `git` is here as well as
# above because cargo fetches the app's Rune crates from a git repository.
makedepends=('rust' 'cargo' 'pkgconf' 'git')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('8677c6d529988a6be8acdcc1b51d67254d3b4c45e9bfed0c56bc39762759fa2d')

build() {
    cd "conductor-arch-$pkgver"
    export LIBSQLITE3_SYS_USE_PKG_CONFIG=1
    # The repository pins its compilers with rust-toolchain.toml and denies
    # some lints. Arch builds with its own, newer rustc, which does not read
    # the pin and may know lints the pinned one does not: a new warning must
    # not fail a package build.
    export RUSTFLAGS="${RUSTFLAGS:-} --cap-lints warn"

    # Rust sidecars: the `archductor` CLI and the `archcar` daemon.
    cargo build --release --locked --bin archcar --bin archductor

    # The desktop app, on Rune. It is a Cargo workspace of its own with its
    # own lock file, so it is built from its directory and its output lands
    # in crates/rune-desktop/target.
    #
    # Crate versions are not bumped per release, so the app is told which one
    # it is: what it answers `--version` with and compares against the update
    # feed. The sidecars are left without it, as before: with it they count
    # as a release build and start checking for updates to files pacman owns.
    (cd crates/rune-desktop &&
        ARCHDUCTOR_RELEASE_VERSION="$pkgver" \
            cargo build --release --locked --bin archductor-rune)
}

package() {
    cd "conductor-arch-$pkgver"

    # CLI + daemon on PATH.
    install -Dm755 target/release/archductor "$pkgdir/usr/bin/archductor"
    install -Dm755 target/release/archcar "$pkgdir/usr/bin/archcar"

    # The desktop app lives in /opt, laid out as the AppImage and the deb lay
    # it out: the app looks for its sidecars in ../share/archductor-desktop/bin
    # from its own folder (crates/rune-desktop/src/daemon/sidecar.rs). They
    # are the two programs above, so link them, not copy them.
    install -Dm755 crates/rune-desktop/target/release/archductor-rune \
        "$pkgdir/opt/$pkgname/bin/archductor-desktop"
    install -d "$pkgdir/opt/$pkgname/share/archductor-desktop/bin"
    ln -s /usr/bin/archcar "$pkgdir/opt/$pkgname/share/archductor-desktop/bin/archcar"
    ln -s /usr/bin/archductor "$pkgdir/opt/$pkgname/share/archductor-desktop/bin/archductor"

    # GUI launcher on PATH, under the name every other package uses for it.
    ln -s "/opt/$pkgname/bin/archductor-desktop" "$pkgdir/usr/bin/archductor-desktop"
    # Backwards-compatible alias from the GTK era; also matches `archductor gtk`.
    ln -s "/opt/$pkgname/bin/archductor-desktop" "$pkgdir/usr/bin/archductor-gtk"

    # Desktop entry + icon so the GUI shows up in application launchers.
    install -Dm644 packaging/archductor.desktop \
        "$pkgdir/usr/share/applications/archductor.desktop"
    install -Dm644 packaging/assets/archductor.png \
        "$pkgdir/usr/share/icons/hicolor/256x256/apps/archductor.png"

    # Bundled fonts, docs, license.
    install -d "$pkgdir/usr/share/fonts/archductor"
    install -m644 packaging/assets/fonts/*.{ttf,otf,txt} \
        "$pkgdir/usr/share/fonts/archductor/"
    install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
