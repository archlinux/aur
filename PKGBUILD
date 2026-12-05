# Maintainer: 朝倉水希 <mizuk1@mzk1.dev>
pkgname=learnx-bin
pkgver=19.1.0
pkgrel=1
pkgdesc='App for Tsinghua University Web Learning'
arch=('x86_64' 'aarch64')
url='https://github.com/robertying/learnX'
license=('LicenseRef-learnX')
depends=('alsa-lib' 'gtk3' 'libnotify' 'libsecret' 'mesa' 'nss' 'xdg-utils')
optdepends=('org.freedesktop.secrets: remember the login')
provides=('learnx')
conflicts=('learnx')
options=('!strip' '!debug')
source=("${pkgname}-${pkgver}-LICENSE::${url}/raw/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.deb::${url}/releases/download/v${pkgver}/learnX-linux-amd64-v${pkgver}.deb")
source_aarch64=("${pkgname}-${pkgver}-aarch64.deb::${url}/releases/download/v${pkgver}/learnX-linux-arm64-v${pkgver}.deb")
sha256sums=('9ae174327eb931b1d6007dd9b925fb7afeac643e37b8dac38492735c8dc84cbc')
sha256sums_x86_64=('4b78bba839910f15e627468ae4cbc71cf8178cb9877d2d0490f655d574dce4f2')
sha256sums_aarch64=('33044e5660418c6e4d52a749cf48d5c7c3c3f6ad28612a609e38cb8c07d676cc')

package() {
    bsdtar -xf data.tar.xz -C "$pkgdir"

    # Updates come from the package manager, not electron-updater.
    rm "$pkgdir/opt/learnX/resources/app-update.yml"
    rm "$pkgdir/opt/learnX/resources/apparmor-profile"
    rm -r "$pkgdir/usr/share/doc"

    install -d "$pkgdir/usr/bin"
    ln -s /opt/learnX/learnx "$pkgdir/usr/bin/learnx"
    install -Dm644 "${pkgname}-${pkgver}-LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
