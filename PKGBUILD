# Maintainer: Marcus Rosado <22052802+marcusbandit@users.noreply.github.com>
# The AUR's anibeam: the native Qt shell built from a release tag. Publish it with
# apps/desktop/packaging/aur/publish.sh after the tag is on GitHub.
pkgname=anibeam
pkgver=2.7.0
pkgrel=1
pkgdesc="Browse, play and track a local anime library (Qt 6 and libmpv)"
arch=(x86_64 aarch64)
url="https://github.com/marcusbandit/Anibeam"
license=(GPL-3.0-or-later)
# qbittorrent-nox is the Downloads page's: Anibeam runs it itself, and uses a qBittorrent you
# already run instead when one answers.
depends=(qt6-base qt6-declarative qt6-svg mpvqt mpv gcc-libs glibc hicolor-icon-theme
         qbittorrent-nox)
makedepends=(rust)
optdepends=(
  'org.freedesktop.secrets: tracker sign-ins kept in the keyring rather than a file'
)
# makepkg's lto option puts -flto=auto into CXXFLAGS; cc-rs hands it to g++, and rustc's
# link step never asks for LTO, so the GCC LTO objects come back as undefined C++ bridge
# symbols. Rust's own LTO is a Cargo profile matter, not a makepkg one.
options=(!lto)
# The release's Discord, AniList and MyAnimeList apps. Empty in the repo on purpose: publish.sh
# fills them into the copy it publishes.
_discord_client_id=
_anilist_client_id=
_mal_client_id=
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('88436d6194152762427dae13d486209136f6b12b168ab42dfe50c2e497ebeb09')

_src() { cd "$srcdir/Anibeam-$pkgver"; }

prepare() {
  _src
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

# What build(), check() and package() share, in one list: a value that differs between build()
# and check() makes the build scripts' rerun-if-env-changed rebuild the crate in check().
_env() {
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  # The version comes from git describe when there is a checkout. A tarball has none, so
  # keep git from finding whatever repository the build directory sits in (an AUR clone)
  # and let the binary say the Cargo version, which is the tag's.
  export GIT_CEILING_DIRECTORIES="$srcdir"
  # A release built from source: the release icon, not the dev one a checkout gets.
  export ANIBEAM_ICON=release
  # A secret without an id belongs to some other MyAnimeList app, not the release's.
  [ -n "${ANIBEAM_MAL_CLIENT_ID+set}" ] || unset ANIBEAM_MAL_CLIENT_SECRET
  # A builder's own apps win over the release's, and an empty value builds without that app.
  export ANIBEAM_DISCORD_CLIENT_ID="${ANIBEAM_DISCORD_CLIENT_ID-$_discord_client_id}"
  export ANIBEAM_ANILIST_CLIENT_ID="${ANIBEAM_ANILIST_CLIENT_ID-$_anilist_client_id}"
  export ANIBEAM_MAL_CLIENT_ID="${ANIBEAM_MAL_CLIENT_ID-$_mal_client_id}"
}

build() {
  _src
  _env
  cargo build --frozen --release -p anibeam
}

check() {
  _src
  _env
  cargo test --frozen --release -p anibeam
}

package() {
  _src
  _env
  # The same tree the anibeam-bin tarball holds: install-tree.sh lays out both. It ships Join
  # from Discord's entry for the Discord id build() compiled in.
  apps/desktop/packaging/linux/install-tree.sh . "$pkgdir" target/release/anibeam
}
