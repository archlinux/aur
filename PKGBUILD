# Maintainer: 朝倉水希 <mizuk1@mzk1.dev>
pkgname=learnx-bin
pkgver=19.4.0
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
sha256sums_x86_64=('6c6a5f1f34f8182f1ec7b47cb6ad61d92b55e7ea96df0201232f4844eb31bfd4')
sha256sums_aarch64=('56becd89cc24da2ccec5a3d7f2f512715830739c11f772912005ce6efc93124d')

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
