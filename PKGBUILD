# Maintainer: Carla Grimm < dgrmm7 [replace this with the swirly a sign] vegri[dot]net >
pkgname=ov-client
pkgver="0.32.11"
pkgrel=1
epoch=
pkgdesc="Client to share and receive spatial realtime Audio"
arch=('x86_64'
	  'aarch64'
	 )
url="https://ovbox.de"
license=('GPL-3.0-only')
groups=()
depends=('jack'
		 'liblo'
		 'libsndfile'
		 'fftw'
		 'gsl'
		 'gtkmm3'
		 'gtk3'
		 'cairomm'
		 'hicolor-icon-theme'
		 'xerces-c'
		 'glibmm'
		 'atkmm'
		 'libsamplerate'
		 'libmatio'
		 'libltc'
		 'libsigc++'
		 'alsa-lib'
		 'gcc-libs'
		 'glib2'
		 'nlohmann-json'
		 'realtime-privileges'
		 'eigen'
		 'boost'
		 'libxml++2.6'
		 'curl'
		 'nodejs'
		 'libsodium'
		)
makedepends=('git'
			 'bash'
			 'make'
			 'cmake'
			 'cunit'
			 'gcc'
			 'vim')
checkdepends=()
optdepends=()
provides=()
conflicts=()
replaces=()
backup=()
options=()
install=
changelog=

source=("git+https://github.com/gisogrimm/${pkgname}.git#tag=v${pkgver}"
		"git+https://github.com/gisogrimm/libov.git"
		"git+https://github.com/gisogrimm/tascar.git"
		"git+https://github.com/gisogrimm/zita-njbridge.git"
		"git+https://github.com/gisogrimm/zita-resampler.git")
noextract=()
b2sums=('SKIP'
		'SKIP'
		'SKIP'
		'SKIP'
		'SKIP')
validpgpkeys=()

prepare() {
	sleep 4
	cd ${srcdir}/${pkgname}
	git submodule init
	git config submodule.libov.url "${srcdir}/libov"
	git config submodule.zita-njbridge.url "${srcdir}/zita-njbridge"
	cat .gitmodules
	git -c protocol.file.allow=always submodule update

	cd libov
	git submodule init
	cat .gitmodules
	git config submodule.tascar.url "${srcdir}/tascar"
	git -c protocol.file.allow=always submodule update
	cd ../zita-njbridge
	git submodule init
	git config submodule.zita-resampler.url "${srcdir}/zita-resampler"
	cat .gitmodules
	git -c protocol.file.allow=always submodule update
	cd ..

	# original makefiles use bashism for pkg-config expansion of libraries
	sed -i -e 's/`pkg-config\(.*\)`/$(shell pkg-config\1)/' $(find . -name Makefile)
}

build() {
	cd $srcdir/$pkgname
	make -j$(nproc)
}

# make libtest pulls https://github.com/google/googletest.git, so it is not used until that is cleaned up
# check() {
# 	cd $srcdir/$pkgname
# 	make libtest
# }

package() {
	cd $srcdir/$pkgname
	make PREFIX="${pkgdir}/usr" install
	echo "
INFO:
To use OV-Client, please create an account at https://box.orlandoviols.com
To use a different server, start with the option \"-s [URL]\"

For minimal stuttering, please enable realtime privileges:
\$ usermod -a -G realtime \$USER
"
}
