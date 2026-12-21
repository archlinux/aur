# Maintainer: asafelobotomy <213836723+asafelobotomy@users.noreply.github.com>

pkgname=crum-bs-bin
_pkgname=crumbs
pkgver=0.11.0
pkgrel=1
pkgdesc="Find and remove app leftovers, caches and system bloat (static binary)"
arch=('x86_64')
url="https://github.com/asafelobotomy/crumbs"
license=('GPL-3.0-or-later')
optdepends=('uq: the Storage and cleanup page in Settings and an "Uninstall…" entry in the app menus'
            'libnotify: the low-space warning')
# Installs /usr/bin/crumbs, as does the unrelated AUR package `crumbs`.
provides=("crum-bs=$pkgver")
conflicts=('crum-bs' 'crumbs')
# The release binary is already stripped, and static.
options=('!strip' '!debug')
# The source tarball (the one crum-bs builds) carries the licence and the uQ files. makepkg
# unpacks it to $_pkgname-$pkgver/, so the binary has a different name.
source=("$_pkgname-$pkgver.tar.gz::$url/releases/download/v$pkgver/$_pkgname-$pkgver.tar.gz")
source_x86_64=("$_pkgname-$pkgver-$CARCH-linux-musl::$url/releases/download/v$pkgver/$_pkgname-$pkgver-$CARCH-linux-musl")
sha256sums=('a0c644092a78943d79a9bd25a2fee8c2f2b94417a01b1bcf4ec56fc8f6a48ce7')
sha256sums_x86_64=('affaf4dac54b7b5888d3eee3eb092e70c7741f0f606793a5dffd76a590f568f3')

conflicts+=('uq<0.3.41')  # uq-compat: from uQ's compat/family.toml

package() {
    install -Dm755 "$_pkgname-$pkgver-$CARCH-linux-musl" "$pkgdir/usr/bin/$_pkgname"
    cd "$_pkgname-$pkgver"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    # uQ integration (inert without uQ): uq/README.md says what each file adds.
    install -Dm644 -t "$pkgdir/usr/share/uq/launcher/actions" uq/launcher/actions/*.appaction
    # Dolphin's "Uninstall with crumbs…" on AppImages and launchers.
    install -Dm644 packaging/kio/crumbs-uninstall.desktop "$pkgdir/usr/share/kio/servicemenus/crumbs-uninstall.desktop"
    # The low-space warning: off until someone switches it on.
    install -Dm644 packaging/systemd/crumbs-watch.service "$pkgdir/usr/lib/systemd/user/crumbs-watch.service"
    install -Dm644 -t "$pkgdir/usr/share/uq/settings/pages/crumbs" uq/pages/crumbs/*
}
