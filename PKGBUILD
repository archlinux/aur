# Maintainer: Sebastian Wiesner <sebastian@swsnr.de>
# Contributor: Michael Cooper <mythmon at gmail dot com>

# Permission to use, copy, modify, and/or distribute this software for any
# purpose with or without fee is hereby granted.

# THE SOFTWARE IS PROVIDED “AS IS” AND THE AUTHOR DISCLAIMS ALL WARRANTIES WITH
# REGARD TO THIS SOFTWARE INCLUDING ALL IMPLIED WARRANTIES OF MERCHANTABILITY
# AND FITNESS. IN NO EVENT SHALL THE AUTHOR BE LIABLE FOR ANY SPECIAL, DIRECT,
# INDIRECT, OR CONSEQUENTIAL DAMAGES OR ANY DAMAGES WHATSOEVER RESULTING FROM
# LOSS OF USE, DATA OR PROFITS, WHETHER IN AN ACTION OF CONTRACT, NEGLIGENCE
# OR OTHER TORTIOUS ACTION, ARISING OUT OF OR IN CONNECTION WITH THE USE OR
# PERFORMANCE OF THIS SOFTWARE.

pkgname=zsa-keymapp-bin
pkgver=2.2.1
pkgrel=1
pkgdesc="See your layers live, check battery, and flash your Oryx layouts over a cable or Bluetooth."
arch=(x86_64)
url="https://www.zsa.io/keymapp"
license=(custom:not-provided)
depends=(zsa-udev gtk3 webkit2gtk-4.1 libayatana-appindicator)
source=("https://downloads.zsa.io/files/keymapp/${pkgver}/Keymapp_${pkgver}_amd64.deb")
sha256sums=('8edd7aff98fb51dc1f0aba2f489c60943420eb91ba2fc44ab8110cc058ad3939')

package() {
	bsdtar -xf data.tar.gz -C "${pkgdir}/"
    mkdir -p "${pkgdir}/usr/share/licenses/${pkgname}"
    echo "No license information provided" > "${pkgdir}/usr/share/licenses/${pkgname}/license.md"
}
