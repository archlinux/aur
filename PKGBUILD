# Maintainer: Julien Virey <julien.virey+aur@gmail.com>
# Contributor: Pivotd <support@penguin-mail.com>

pkgname=penguin-mail-bin
pkgver=1.1.2
pkgrel=1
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
# gpg --keyserver hkps://keyserver.ubuntu.com --recv-keys FE3C3B6E699AF939DC4670DCF3A853035C3E2B8E
validpgpkeys=('FE3C3B6E699AF939DC4670DCF3A853035C3E2B8E')
sha256sums=('5ce27b06d5cc0325ba6cd546189cbe83fdfe623c2515a66e29943901d17893f3'
            '0436a0cbcb3bf3ae4fbff81d8c6ed13fb7a3f92b278387f3b6bf7ebe0dd6b051'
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
