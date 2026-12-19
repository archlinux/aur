# Maintainer: AlphaLynx <alphalynx at alphalynx dot dev>

pkgname=proton-authenticator-bin
_name=${pkgname%-bin}
pkgver=1.1.7
pkgrel=1
pkgdesc='2FA app from Proton to securely sync and backup 2FA codes'
arch=(x86_64)
url=https://proton.me/authenticator
license=(GPL-3.0-or-later)
depends=(cairo
         dbus
         gdk-pixbuf2
         glib2
         glibc
         gtk3
         hicolor-icon-theme
         libgcc
         libsoup3
         webkit2gtk-4.1)
provides=($_name)
conflicts=($_name)
source_x86_64=(https://proton.me/download/authenticator/linux/ProtonAuthenticator_${pkgver}_amd64.deb)
sha512sums_x86_64=('6d4306b4c3ee09cbf567063218169266b0690b38c8e33606e3837c3a3808bbf08735d53051b6b5295312a272ca7b6048825b0d69c382fd90ae4397436bdf664a')
b2sums_x86_64=('c04c91b5f4a1ee8b2467599ab2e7069f085fdae6455610e1df980b2c02872cf043be1eaf8dd07583c3f25bbec9b55f4f5c602e865973b216d47954d928a64443')

prepare() {
    tar -xf data.tar.gz

    # Fix NVIDIA issue by disabling explicit sync
    sed -i 's/Exec=proton-authenticator/Exec=env __NV_DISABLE_EXPLICIT_SYNC=1 proton-authenticator/' \
        "usr/share/applications/Proton Authenticator.desktop"
}

package() {
    cp -r usr "$pkgdir/"
}
