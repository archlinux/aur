# Maintainer: jaoppb <joaopedroperes06@gmail.com>
pkgname=cranky-bin
pkgver=0.15.0
pkgrel=1
pkgdesc="A minimalist, performant, and modular bar for Hyprland (pre-built binary)"
arch=('x86_64')
url="https://github.com/jaoppb/cranky"
license=('MIT')
depends=('glibc' 'libgcc' 'libxkbcommon' 'fontconfig' 'dbus')
optdepends=('uwsm: for systemd session management')
provides=("cranky=${pkgver}")
conflicts=('cranky')
# The release binary is already stripped, and no debug info ships.
options=('!debug')

source=("${pkgname}-${pkgver}.tar.gz::${url}/releases/download/v${pkgver}/cranky-v${pkgver}-${CARCH}.tar.gz"
        "cranky.service::${url}/raw/v${pkgver}/contrib/systemd/cranky.service"
        "cranky-uwsm.service::${url}/raw/v${pkgver}/contrib/systemd/cranky-uwsm.service")
sha256sums=('f540bac7fe1c6430d398ca46ed443a6730ce4d6dfae6861dc9ebc53457fba841'
            'c741f785ec0ec981755f59f33234c6ff6d350bfd9854755066625848a37a5407'
            'f5a71825ceef498bc0b9087a8f63ecfe6a383c927441babed21d3024a3d8bafe')

package() {
	cd "${srcdir}"

	# Install the binary
	install -Dm755 "cranky" "${pkgdir}/usr/bin/cranky"

	# Install documentation and license
	install -Dm644 README.md "${pkgdir}/usr/share/doc/cranky/README.md"
	install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"

	# Install systemd unit files
	install -Dm644 "cranky.service" "${pkgdir}/usr/lib/systemd/user/cranky.service"
	install -Dm644 "cranky-uwsm.service" "${pkgdir}/usr/lib/systemd/user/cranky-uwsm.service"
}

