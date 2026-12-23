# Maintainer: nemanjan00 <nemanjan00+aur@gmail.com>
# Contributor: Filipe Laíns (FFY00) <filipe.lains@gmail.com>
# Contributor: Michal Krenek (Mikos) <m.krenek@gmail.com>

_pkgname=sdrangel
pkgname=$_pkgname-git
pkgver=8.3.0.r166.718bea936
pkgrel=1
pkgdesc='Qt6/OpenGL SDR and signal analyzer frontend.'
arch=('x86_64' 'i686' 'arm' 'armv6h' 'armv7h' 'aarch64')
url='https://github.com/f4exb/sdrangel'
license=('GPL-3.0-or-later')
depends=('opencv' 'fftw' 'cm256cc' 'pulse-native-provider' 'libunwind' 'hicolor-icon-theme'
         'qt6-base' 'qt6-multimedia' 'qt6-websockets' 'qt6-positioning' 'qt6-charts' 'qt6-serialport'
         'qt6-declarative' 'qt6-location' 'qt6-speech' 'qt6-webengine' 'qt6-svg' 'qt6-scxml' 'qt6-5compat')

# libsigmf requires the vendored version at https://github.com/f4exb/libsigmf/tree/new-namespaces, which isn't packaged yet
makedepends=('git' 'cmake' 'boost' 'doxygen' 'graphviz' 'qt6-tools'
             'ffmpeg' 'zlib' 'faad2' 'sgp4' 'aptdec' 'codec2' 'hidapi' 'flac' 'hamlib'
             'libmirisdr6' 'rtl-sdr' 'hackrf' 'libiio' 'limesuite' 'bladerf' 'libperseus-sdr' 'airspy' 'airspyhf' 'libxtrx' 'libuhd')
optdepends=('ffmpeg: DATV demodulator'
            'zlib: DAB demodulator'
            'faad2: DAB+ audio'
            'sgp4: satellite tracker'
            'aptdec: APT (weather satellite) decoder'
            'codec2: FreeDV modulator/demodulator'
            'flac: FLAC audio support'
            'hamlib: AudioCATSISO CAT control'

            'libmirisdr6: SDRPlay (old models) support'
            'hidapi: FUNcube Dongle support'
            'rtl-sdr: RTLSDR support'
            'hackrf: HackRF support'
            'libiio: PlutoSDR support'
            'limesuite: LimeSDR support'
            'bladerf: BladeRF support'
            'libperseus-sdr: Perseus SDR support'
            'airspy: Airspy support'
            'airspyhf: Airspy HF+ support'
            'libxtrx: XTRX SDR support'
            'libuhd: USRP support'
)
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
source=("git+$url")
sha512sums=('SKIP')

pkgver() {
	cd "$_pkgname"
	git describe --long --tags | sed 's/^v//;s/\([^-]*-\)g/r\1/;s/-/./g;s/\.rc./rc/g'
}

build() {
	# https://bugs.gentoo.org/704322
	export CXXFLAGS="$CXXFLAGS -fpermissive"
	cmake -B build -S "$_pkgname" \
		-Wno-dev \
		-DARCH_OPT="" \
		-DCMAKE_BUILD_TYPE=Release \
		-DCMAKE_INSTALL_PREFIX=/usr \
		-DENABLE_QT6=ON \
		-DBUILD_MCP_BUNDLE=OFF \
		-DCM256CC_INCLUDE_DIR=/usr/include/cm256cc

	make -C build
}

package() {
	make -C build DESTDIR="$pkgdir" install
}

# vim: set noet ts=4
