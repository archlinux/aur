# Arch Linux PKGBUILD for ForskScope.
# makepkg downloads the source directly from GitHub's own per-tag archive
# (F43: the project's custom source archive was dropped - it duplicated
# GitHub's automatic one exactly, differing only in an omitted top-level
# directory that existed solely to suit this file's old cd "$srcdir").

pkgname=forskscope
# Keep pkgver in sync with [workspace.package] version in Cargo.toml on each release.
pkgver=0.206.0
pkgrel=1
pkgdesc="Local-first cross-platform diff and merge tool"
arch=('x86_64')
url="https://github.com/forskscope/forskscope"
license=('Apache-2.0')
# F81 is closed: F179 removed the libxdo linkage (see vendor/README.md), so
# xdotool is no longer a runtime dependency here.
depends=('webkit2gtk-4.1' 'gtk3')
makedepends=('cargo' 'pkg-config' 'openssl')
source=("$pkgname-$pkgver.tar.gz::https://github.com/forskscope/forskscope/archive/refs/tags/$pkgver.tar.gz")
# SKIP here is permanent, not a gap to close before the next release
# (RFC-081): pkgver above names an unreleased version for nearly this
# file's entire life, since cargo xtask version-sync ties it to the
# workspace version and the workspace bumps immediately after each tag.
# There is essentially never a tagged tarball in the tree to hash. The
# real hash is computed at publish time by .github/workflows/aur-publish.yml,
# straight from the released tag's archive, and written only into the
# copy of this file that workflow pushes to the AUR - never committed
# here. This file is a template; do not copy it and run `makepkg -si`
# expecting a verified download (see docs/src/users/installation.md's
# Arch section for the supported path).
sha256sums=('0a5eb6f615e9d0aa9abe6c6cbb9e849fa99b4fdd5776a55af2f8ab3cca2e2f69')

build() {
    cd "$pkgname-$pkgver"
    # F180: this build is updated by pacman, not by the app's own Check for
    # updates button - FORSKSCOPE_CHANNEL tells the About dialog to say so
    # ("Update with your AUR helper") instead of linking a GitHub download.
    export FORSKSCOPE_CHANNEL=aur
    # No -p: builds every workspace member's default target. RFC-096 §1:
    # one executable - forskscope - with compare/mcp as its own
    # subcommands; forskscope-commands is a library, not a separate binary.
    cargo build --release --locked
}

package() {
    cd "$pkgname-$pkgver"
    install -Dm755 "target/release/forskscope" "$pkgdir/usr/bin/forskscope"
    install -Dm644 "packaging/linux/io.github.forskscope.forskscope.desktop" \
        "$pkgdir/usr/share/applications/io.github.forskscope.forskscope.desktop"
    # RFC-095 §5: the icon, installed under the same hicolor convention the
    # Flatpak uses, so `Icon=` in the desktop file above needs no change.
    # The guard stays: a source tree without it (a sparse checkout) still
    # packages, just without an icon, rather than failing the build.
    local icon="packaging/linux/icons/hicolor/scalable/apps/io.github.forskscope.forskscope.svg"
    if [[ -f "$icon" ]]; then
        install -Dm644 "$icon" \
            "$pkgdir/usr/share/icons/hicolor/scalable/apps/io.github.forskscope.forskscope.svg"
    fi
    install -Dm644 "LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 "NOTICE" "$pkgdir/usr/share/licenses/$pkgname/NOTICE"
    # F250: already committed in the source tree (see THIRD-PARTY-LICENSES.txt's
    # own --check gate) - nothing extra to build or fetch here.
    install -Dm644 "THIRD-PARTY-LICENSES.txt" \
        "$pkgdir/usr/share/licenses/$pkgname/THIRD-PARTY-LICENSES.txt"
}
