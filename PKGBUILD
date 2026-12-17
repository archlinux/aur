# Maintainer: novesce <120620395+novesce@users.noreply.github.com>
pkgname=liney-bin
pkgver=1.3.25
pkgrel=1
pkgdesc='Unofficial LINE desktop client for Linux, packaged from the upstream Liney release'
arch=('x86_64')
url='https://github.com/Cytech-Team/Liney'
license=('LicenseRef-TLL-1.1')
depends=('alsa-lib' 'at-spi2-core' 'cairo' 'dbus' 'expat' 'glib2' 'glibc'
         'gtk3' 'libcups' 'libgcc' 'libnotify' 'libpipewire' 'libsecret'
         'libstdc++' 'libx11' 'libxcb' 'libxcomposite' 'libxdamage' 'libxext'
         'libxfixes' 'libxkbcommon' 'libxrandr' 'libxss' 'libxtst' 'mesa'
         'nspr' 'nss' 'pango' 'systemd-libs' 'util-linux-libs' 'wayland' 'xdg-utils')
optdepends=('gnome-keyring: persist credentials using Secret Service'
            'kwallet: persist credentials using KDE Wallet'
            'libayatana-appindicator: tray integration on supported desktops'
            'xdg-desktop-portal: screen sharing on supported desktops')
provides=("liney=$pkgver")
conflicts=('liney')
options=('!strip' '!debug')
_deb="Liney-${pkgver}-amd64.deb"
_license="Liney-${pkgver}-LICENSE"
source=("$url/releases/download/v$pkgver/$_deb"
        "$_license::https://raw.githubusercontent.com/Cytech-Team/Liney/v$pkgver/LICENSE")
sha256sums=('a60a73958a37cbfc62cf32ee8c9c9bcb21d1d4e258d8a33f329cc0e14bef1fbe' 'b5097c45019b7a75b1f95772aef9a58445ff0e0882f49bec19b17ebfc6fbb103')
noextract=("$_deb")

package() {
    local archive
    set -o pipefail
    archive=$(bsdtar -tf "$srcdir/$_deb" | grep -Ex 'data\.tar\.(xz|gz|zst)')
    bsdtar -xOf "$srcdir/$_deb" "$archive" |
        bsdtar --no-same-owner --no-acls --no-xattrs --no-fflags -xf - -C "$pkgdir" \
            ./opt/Liney ./usr/share/applications/dev.cytechteam.liney.desktop \
            ./usr/share/icons/hicolor ./usr/share/doc/liney

    install -d "$pkgdir/usr/bin"
    ln -s ../../opt/Liney/liney "$pkgdir/usr/bin/liney"
    # Arch enables unprivileged user namespaces for Chromium's sandbox.
    chmod 0755 "$pkgdir/opt/Liney/chrome-sandbox"
    install -Dm644 "$srcdir/$_license" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    printf 'Unofficial Arch packaging of the upstream Liney binary.\nCorresponding source: %s/archive/refs/tags/v%s.tar.gz\n' \
        "$url" "$pkgver" > "$pkgdir/usr/share/doc/liney/arch-package.txt"
}
