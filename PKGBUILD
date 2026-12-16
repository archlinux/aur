# Maintainer: Carla Grimm < dgrmm7 [replace this with the swirly a sign] vegri[dot]net >
pkgname=ov-client
pkgver="0.32.11"
pkgrel=1
epoch=
pkgdesc="Client to share and receive spatial realtime Audio"
arch=('x86_64'
	  'arm64'
	  'armhf'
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
		 'glibmm'
		 'glibc'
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
			 'vim'
			 'pkg-config')
checkdepends=()
optdepends=()
provides=('ov-client'
		  'ovbox')
conflicts=()
replaces=()
backup=()
options=()
install=
changelog=
source=()
noextract=()
b2sums=()
validpgpkeys=()

prepare() {
	if ! [ -d ov-client ]
	then
		git clone https://github.com/gisogrimm/ov-client.git
	else
		cd ov-client
		git checkout master
		cd ..
	fi
	cd ov-client
	git pull
	git submodule update --init --recursive
	git checkout -q 6c2891119f71898803e01945dbcf671dd0aeccac
	# original makefiles use bashism for pkg-config expansion of libraries
	sed -i -e 's/`pkg-config\(.*\)`/$(shell pkg-config\1)/' $(find . -name Makefile)
}

build() {
	cd ov-client
	# the make routine only works on a clean repository
	make clean
	make -j
}

check() {
	cd ov-client
	make libtest
}

package() {
	cd ov-client
	make PREFIX="${pkgdir}/usr" install
	echo "
INFO:
To use OV-Client, please create an account at https://box.orlandoviols.com
To use a different server, start with the option \"-s [URL]\"

For minimal stuttering, please enable realtime privileges:
\$ usermod -a -G realtime \$USER
"
}
