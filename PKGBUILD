# Maintainer: Julien Virey <julien.virey+aur@gmail.com>
# Contributor: Pivotd <support@penguin-mail.com>

pkgname=penguin-mail-bin
pkgver=1.1.1
pkgrel=2
pkgdesc="Mail and calendar for Linux (prebuilt binaries from the GitHub release)"
arch=('x86_64')
url="https://github.com/c9dev/penguin-mail"
license=('GPL-3.0-or-later')
provides=('penguin-mail')
conflicts=('penguin-mail')
depends=(gtk4 libadwaita webkitgtk-6.0 gnupg hicolor-icon-theme
         glibc libgcc glib2 cairo pango gdk-pixbuf2 graphene)
optdepends=('gnome-shell-extension-appindicator: tray icon on GNOME Shell'
            'gnome-online-accounts: use your gnome account'
            'bubblewrap: run assistant skill scripts'
            'xdg-dbus-proxy: run assistant skill scripts')
options=('!debug')

source=("${pkgname%-bin}-$pkgver-1-x86_64.pkg.tar.zst::$url/releases/download/v$pkgver/${pkgname%-bin}-$pkgver-1-x86_64.pkg.tar.zst"
        "SHA256SUMS-$pkgver::$url/releases/download/v$pkgver/SHA256SUMS"
        "SHA256SUMS-$pkgver.sig::$url/releases/download/v$pkgver/SHA256SUMS.asc")

# Import packaging key with:
# gpg --import <( curl -s https://c9dev.github.io/penguin-mail/penguin-mail-archive-keyring.gpg )
#
# Disabled at the moment, because the key is not published.
#validpgpkeys=('FE3C3B6E699AF939DC4670DCF3A853035C3E2B8E')
sha256sums=('b2f9e4f93181192a2c1dd1eee2150cb067a540bb30bd17ecb80f4a95832501d0'
            '7abc776f1a0c2557fad8a80766699dcc8c014c671e6d2c5c81107b8d9ef2d0b9'
            'SKIP')

noextract=("${pkgname%-bin}-$pkgver-1-x86_64.pkg.tar.zst")

prepare() {
  sha256sum --ignore-missing -c "SHA256SUMS-$pkgver"
}

package() {
    # The download is already a pacman package tree; lift its files
    # straight into this one instead of rebuilding them. Its own
    # .PKGINFO, .BUILDINFO and .MTREE belong to that build, not this one.
    bsdtar -xf "${pkgname%-bin}-$pkgver-1-x86_64.pkg.tar.zst" -C "$pkgdir" \
        --exclude .PKGINFO --exclude .BUILDINFO --exclude .MTREE
}
