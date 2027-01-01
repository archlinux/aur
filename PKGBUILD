# Maintainer: Sematre <sematre at gmx dot de>
pkgname=xvcd-pico-git
pkgver=r8.eeac7d0
pkgrel=1

pkgdesc="Xilinx Virtual Cable (XVC) server for using a Raspberry Pi Pico as a JTAG adapter."
arch=('x86_64' 'aarch64')
url="https://github.com/kholia/xvc-pico"
license=('Apache-2.0 AND CC0-1.0')

depends=('glibc' 'libusb')
optdepends=('openfpgaloader: Program FPGAs without Vivado')
makedepends=('cmake' 'git')

provides=("xvcd-pico=${pkgver}")
conflicts=('xvcd-pico')

source=("git+${url}.git")
sha256sums=('SKIP')

pkgver() {
	cd "${srcdir}/xvc-pico"
	printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
	cd "${srcdir}/xvc-pico"

	# Arch has no plugdev group, so rely on the uaccess tag alone.
	# Also drop the dirtyJTAG rule, xvcd-pico doesn't support that device.
	sed -i -e '/^# dirtyJTAG$/,/^$/d' \
		-e 's/ MODE="664", GROUP="plugdev",//' 99-programming-adapters.rules
	if grep -q -e plugdev -e c0ca 99-programming-adapters.rules ||
		! grep -q '"000a", TAG+="uaccess"$' 99-programming-adapters.rules; then
		echo "Unexpected udev rules, check upstream changes" >&2
		return 1
	fi
}

build() {
	cd "${srcdir}"
	cmake -B build -S xvc-pico/daemon \
		-DCMAKE_BUILD_TYPE=None \
		-DCMAKE_INSTALL_PREFIX=/usr \
		-DCMAKE_POLICY_VERSION_MINIMUM=3.5
	cmake --build build
}

package() {
	# Install application
	DESTDIR="${pkgdir}" cmake --install "${srcdir}/build"

	# Install udev rules (uaccess only works in files sorted before 73-seat-late.rules)
	install -Dm644 "${srcdir}/xvc-pico/99-programming-adapters.rules" "${pkgdir}/usr/lib/udev/rules.d/60-xvcd-pico.rules"

	# Install docs
	install -Dm644 "${srcdir}/xvc-pico/README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
