# Maintainer: Julien Virey <julien.virey+aur@gmail.com>
# Contributor: Pivotd <support@penguin-mail.com>

pkgname=penguin-mail-bin
pkgver=1.1.3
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
sha256sums=('516be82cb5743c2f4fbe8fadfb6ec77e6a2f226f4f59a69da57a95a69fe9e574'
            '1ea3bea7d515f3e924b366a258ff57c5eb75c53ff9adc84d18f48ba5e516e957'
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
