# Maintainer: Sematre <sematre at gmx dot de>
pkgname=picotool
_pkgver=2.3.1
pkgver=${_pkgver//-/.}
pkgrel=2

pkgdesc="Tool for working with RP2040/RP2350 binaries, and interacting with RP2040/RP2350 devices."
arch=('x86_64' 'aarch64')
url="https://github.com/raspberrypi/picotool"
license=('BSD-3-Clause')

depends=('glibc' 'libgcc' 'libstdc++' 'libusb')
makedepends=('pico-sdk' 'cmake')

source=("${pkgname}-${pkgver}.tar.gz::${url}/releases/download/${_pkgver}/${pkgname}-${_pkgver}.tar.gz")
sha256sums=('1e343345b6dbabea20cf52f755fac96b32d7fa2074e50e2094a623110f1eb9b9')

prepare() {
	cd "${pkgname}-${_pkgver}"

	# Arch has no plugdev group. Access is already granted through the
	# uaccess rules further down in the same file, so drop the plugdev block.
	sed -i '/^# Rules for plugdev access$/,/^$/d' udev/60-picotool.rules
	if grep -q plugdev udev/60-picotool.rules; then
		error "udev rules still reference plugdev, check upstream changes"
		return 1
	fi
}

build() {
	if [ -z "${PICO_SDK_PATH}" ]; then
		if [ -d "/usr/share/pico-sdk" ]; then
			warning "PICO_SDK_PATH is not set! Using default path: /usr/share/pico-sdk"
			export PICO_SDK_PATH=/usr/share/pico-sdk
		else
			error "Couldn't find pico-sdk! Is it set up?"
			exit 1
		fi
	fi

	cd "${srcdir}"
	cmake -B build -S "${pkgname}-${_pkgver}" -DCMAKE_INSTALL_PREFIX=/usr -DCMAKE_POLICY_VERSION_MINIMUM=3.5
	cmake --build build
}

package() {
	# Install application etc
	DESTDIR="$pkgdir" cmake --install build

	# Install udev rules
	install -Dm644 "${srcdir}/${pkgname}-${_pkgver}/udev/60-picotool.rules" -t "${pkgdir}/usr/lib/udev/rules.d/"

	# Install docs
	install -Dm644 "${srcdir}/${pkgname}-${_pkgver}/README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"

	# Install license
	install -Dm644 "${srcdir}/${pkgname}-${_pkgver}/LICENSE.TXT" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
