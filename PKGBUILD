# Maintainer: asafelobotomy <213836723+asafelobotomy@users.noreply.github.com>

# The AUR name `crumbs` belongs to an unrelated tool; this package installs
# crumBS as /usr/bin/crumbs, so it conflicts with that one.
pkgname=crum-bs
_pkgname=crumbs
pkgver=0.12.2
pkgrel=1
pkgdesc="Find and remove app leftovers, caches and system bloat"
arch=('x86_64')
url="https://github.com/asafelobotomy/crumbs"
license=('GPL-3.0-or-later')
depends=('gcc-libs' 'glibc')
optdepends=('uq: the Storage and cleanup page in Settings and an "Uninstall…" entry in the app menus'
            'libnotify: the low-space warning')
makedepends=('cargo')
conflicts=('crumbs')
# Rust's own LTO is set in the release profile.
options=('!lto')
# The release uploads this tarball (git archive of the tag).
source=("$url/releases/download/v$pkgver/$_pkgname-$pkgver.tar.gz")
sha256sums=('46a4370db1cef432306ee9761d15873d12ada3dd39ab6a4118a27e406d2aac65')

conflicts+=('uq<0.3.41')  # uq-compat: from uQ's compat/family.toml

prepare() {
    cd "$_pkgname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd "$_pkgname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --frozen --release -p crumbs-cli
}

check() {
    # Every release's tests passed in CI before it was tagged. Running them again while the
    # package installs only makes setup longer, and a test that needs a terminal or a
    # session can fail in a clean build. UQ_CHECK=1 runs them.
    [ -n "${UQ_CHECK:-}" ] || { msg2 'skipping tests (CI runs them; set UQ_CHECK=1 to run)'; return 0; }
    cd "$_pkgname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    # The test suite runs in the debug profile: release builds refuse the
    # fixture roots the tests rely on.
    cargo test --frozen --workspace
}

package() {
    cd "$_pkgname-$pkgver"
    install -Dm755 target/release/crumbs "$pkgdir/usr/bin/crumbs"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
    # uQ integration (inert without uQ): uq/README.md says what each file adds.
    install -Dm644 -t "$pkgdir/usr/share/uq/launcher/actions" uq/launcher/actions/*.appaction
    # Dolphin's "Uninstall with crumbs…" on AppImages and launchers.
    install -Dm644 packaging/kio/crumbs-uninstall.desktop "$pkgdir/usr/share/kio/servicemenus/crumbs-uninstall.desktop"
    # The low-space warning: off until someone switches it on.
    install -Dm644 packaging/systemd/crumbs-watch.service "$pkgdir/usr/lib/systemd/user/crumbs-watch.service"
    install -Dm644 packaging/systemd/crumbs-upkeep.service "$pkgdir/usr/lib/systemd/user/crumbs-upkeep.service"
    install -Dm644 packaging/systemd/crumbs-upkeep.timer "$pkgdir/usr/lib/systemd/user/crumbs-upkeep.timer"
    install -Dm644 -t "$pkgdir/usr/share/uq/settings/pages/crumbs" uq/pages/crumbs/*
    install -Dm644 -t "$pkgdir/usr/share/uq/diag" uq/diag/*.toml
}
