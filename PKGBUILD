# Maintainer: asafelobotomy <213836723+asafelobotomy@users.noreply.github.com>

pkgname=crum-bs-bin
_pkgname=crumbs
pkgver=0.15.0
pkgrel=1
pkgdesc="Find and remove app leftovers, caches and system bloat: a command and a window (prebuilt)"
arch=('x86_64')
url="https://github.com/asafelobotomy/crumbs"
license=('GPL-3.0-or-later')
# The command is static; the window uses the system's Qt.
depends=('gcc-libs' 'glibc' 'qt6-base' 'qt6-declarative' 'qt6-svg' 'hicolor-icon-theme')
optdepends=('uq: the Storage and cleanup page in Settings and an "Uninstall…" entry in the app menus'
            'libnotify: the low-space warning'
            'qt6-wayland: the window on Wayland')
# Installs /usr/bin/crumbs, as does the unrelated AUR package `crumbs`.
provides=("crum-bs=$pkgver")
conflicts=('crum-bs' 'crumbs')
# The release binaries are already stripped.
options=('!strip' '!debug')
# The source tarball (the one crum-bs builds) carries the licence and the uQ files. makepkg
# unpacks it to $_pkgname-$pkgver/, so the binary has a different name.
source=("$_pkgname-$pkgver.tar.gz::$url/releases/download/v$pkgver/$_pkgname-$pkgver.tar.gz")
source_x86_64=("$_pkgname-$pkgver-$CARCH-linux-musl::$url/releases/download/v$pkgver/$_pkgname-$pkgver-$CARCH-linux-musl"
               "$_pkgname-gui-$pkgver-$CARCH-linux::$url/releases/download/v$pkgver/$_pkgname-gui-$pkgver-$CARCH-linux")
sha256sums=('e50bb56c07d6b7e899106a1278f236bbb7ec9815391b401664fdf7fc0fa4981d')
sha256sums_x86_64=('b40fbec88911662b0e7a8a0e616d7d5a30eee1ed574116eb81c389c065b5ee6c' '77696de4d303afc4f3ff59c56b0dc9b288aa02083015260dc27f627ea60f0a83')

conflicts+=('uq<0.3.41')  # uq-compat: from uQ's compat/family.toml

package() {
    install -Dm755 "$_pkgname-$pkgver-$CARCH-linux-musl" "$pkgdir/usr/bin/$_pkgname"
    install -Dm755 "$_pkgname-gui-$pkgver-$CARCH-linux" "$pkgdir/usr/bin/$_pkgname-gui"
    cd "$_pkgname-$pkgver"
    # The window (crumbs-gui): its launcher, icon and app description.
    install -Dm644 gui/packaging/io.github.asafelobotomy.crumbs.desktop -t "$pkgdir/usr/share/applications"
    install -Dm644 gui/packaging/io.github.asafelobotomy.crumbs.metainfo.xml -t "$pkgdir/usr/share/metainfo"
    install -Dm644 gui/icons/crumbs.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/io.github.asafelobotomy.crumbs.svg"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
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
