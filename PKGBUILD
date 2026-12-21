# Maintainer: KafCoppelia <k740677208@gmail.com>

pkgname=grass-desktop-node
pkgver=8.1.2
pkgrel=1
pkgdesc="The Grass Desktop Node is a lightweight standalone application that is designed to run on any desktop.
    Users of the desktop node are awarded priority network traffic and are able to earn additional rewards for
    occasional access to the user's bandwidth."
arch=('x86_64')
license=('LicenseRef-Grass')
url="https://app.grass.io/dashboard"
depends=(
    'cairo' 'gdk-pixbuf2' 'glib2' 'glibc' 'gtk3' 'hicolor-icon-theme'
    'libayatana-appindicator' 'libgcc' 'libsoup3' 'webkit2gtk-4.1'
)
source=(
    "https://files.grass.io/file/grass-extension-upgrades/v${pkgver}/grass-desktop_${pkgver}_amd64.deb"
)
sha256sums=('bfdf2d9c7fb643a57bb5266046467ee4056e34b12513a1f6cfe7fbfc0beb7451')
options=('!strip')

package() {
    bsdtar -xf "$srcdir/data.tar.gz" -C "$pkgdir"
    install -d "$pkgdir/usr/share/licenses/$pkgname"
    printf '%s\n' 'Grass Desktop Node is subject to the Grass General Terms and Conditions.' \
        'https://www.grass.io/terms-and-conditions/' > "$pkgdir/usr/share/licenses/$pkgname/TERMS"
}
