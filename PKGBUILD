# Maintainer: jaoppb <joaopedroperes06@gmail.com>
pkgname=cranky-bin
pkgver=0.22.0
pkgrel=1
pkgdesc="A minimalist, performant, and modular bar for Hyprland (pre-built binary)"
arch=('x86_64')
url="https://github.com/jaoppb/cranky"
license=('MIT')
depends=('glibc' 'libgcc' 'libxkbcommon' 'fontconfig' 'dbus'
         'ttf-firacode-nerd')
optdepends=('uwsm: for systemd session management'
            'pulse-native-provider: volume state for the audio signal')
provides=("cranky=${pkgver}")
conflicts=('cranky')
# The release binary is already stripped, and no debug info ships.
options=('!debug')

source=("${pkgname}-${pkgver}.tar.gz::${url}/releases/download/v${pkgver}/cranky-v${pkgver}-${CARCH}.tar.gz"
        "cranky.service::${url}/raw/v${pkgver}/contrib/systemd/cranky.service"
        "cranky-uwsm.service::${url}/raw/v${pkgver}/contrib/systemd/cranky-uwsm.service")
sha256sums=('469f9939fdd461c216b0eefe61f72c8d4a5ba0fea27f9ecec1d355c948b93d7b'
            'e3a56c7a2b8475f6f0a0908e8d91c0b1bcc965f6e3fdf51834a9359d76d446d4'
            'b763a0d9cdea72b009466e03fec984ae069dd3f373346c869ce4edd87f7c0382')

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

