# Maintainer: Glax its@glax.dev
pkgname=mica-bin
pkgver=2.0.0
pkgrel=1
pkgdesc="Use your Android phone as a microphone"
arch=('x86_64')
url="https://github.com/acaimingus/Mica"
license=('MIT')
source=("${pkgname}-listener-${pkgver}_${pkgrel}::${url}/releases/download/${pkgver}/mica-listener" # binary
	"${pkgname}-pairing-${pkgver}_${pkgrel}::${url}/releases/download/${pkgver}/mica-pairing" # pairing
	"MicaListener.desktop"
	"micalistener.service::${url}/raw/refs/heads/main/Packaging/Debian/usr/lib/systemd/user/micalistener.service" # systemd service
	"micalistener.install")
sha256sums=("9d5e591c36671428a25d8d69857a261ccbd65ebf3b69755f8dba6a0aa9f3ff03"
	"9d56f73366b36e3d9889c004f3f2e6fbff0f1b9a9c45bcd447803ba6f5ea128f"
	"ccad0d61376365af60bd81ed1bd4d56c057d9959ffe341a98f7022990059048c"
	"93f41dea2c95a51d7ee412f377b3ea7aa01d171da3227a6f2ebd3c667d7de7ee"
	"f98a73249a1bbb34b9562e21d5fab2fd95cfbf41c470eed4e89abcacbdb812f9")
noextract=("${pkgname}-listener-${pkgver}_${pkgrel}"
	"${pkgname}-pairing-${pkgver}_${pkgrel}")
provides=("mica" "mica-listener" "mica-pairing")
conflicts=("micalistener") # old name
install="micalistener.install"
depends=("avahi" "pipewire")
optdepends=("systemd: Automatic service startup")

package() {
	# Copy files
	install -Dm755 "${srcdir}/${pkgname}-listener-${pkgver}_${pkgrel}" "${pkgdir}/usr/bin/mica-listener"
	install -Dm755 "${srcdir}/${pkgname}-pairing-${pkgver}_${pkgrel}" "${pkgdir}/usr/bin/mica-pairing"

	# Add .desktop entry
	install -Dm644 "${srcdir}/MicaListener.desktop" "${pkgdir}/usr/share/applications/MicaListener.desktop"

	# Install service
	install -Dm644 "${srcdir}/micalistener.service" "${pkgdir}/usr/lib/systemd/user/micalistener.service"
}
