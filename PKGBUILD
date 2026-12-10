# Maintainer: Nowaker <spam@nowaker.net>
# Based on the Arch Linux nextcloud-client package:
# Maintainer: Caleb Maclennan <caleb@alerque.com>
# Maintainer: Christian Heusel <gromit@archlinux.org>
# Contributor: Chih-Hsuan Yen <yan12125@archlinux.org>
# Contributor: Fabian Bornschein <fabiscafe@mailbox.org>
# Contributor: Tyler Dence <tyzoid@archlinux32.org>
# Contributor: Konstantin Shalygin <k0ste@k0ste.ru>
# Contributor: Stefan Morgenthaler <dev@morgenthaler.at>

_pkgname=nextcloud-client
pkgname=nextcloud-client-download-retry-fix
pkgdesc='Nextcloud desktop client, with the fix for downloads corrupted by the retry after a dropped connection (nextcloud/desktop#11229)'
pkgver=35.0.5
pkgrel=1
arch=(x86_64)
url='https://nextcloud.com/'
_url=https://github.com/nextcloud/desktop
license=(GPL-2.0-or-later)
depends=(
    hicolor-icon-theme
    karchive
    kdbusaddons
    kdsingleapplication
    kguiaddons
    libcanberra
    libcloudproviders
    libp11
    openssl
    qt6-5compat
    qt6-base
    qt6-declarative
    qt6-svg
    qt6-websockets
    qtkeychain-qt6
    sqlite
    xcb-util-cursor
    xdg-utils
 )
makedepends=(
    cmocka
    doxygen
    extra-cmake-modules
    git
    kio
    librsvg
    python-sphinx
    qt6-tools
)
conflicts=(nextcloud-client nextcloud-client-cloudproviders)
provides=("nextcloud-client=2:$pkgver" nextcloud-client-cloudproviders)
optdepends=('kio: integration with Dolphin'
            'nemo-python: integration with Nemo'
            'nautilus-python: integration with Nautilus'
            'python-caja: integration with Caja')
backup=('etc/Nextcloud/sync-exclude.lst')
source=("$_pkgname::git+$_url.git?signed#tag=v$pkgver"
        0001-fix-tray-include-QFileInfo-in-asyncimageresponse.cpp.patch
        0001-test-tray-give-TrayAccountMenuQtTest-a-fixed-1920x10.patch
        0001-fix-propagatedownload-start-the-body-over-when-a-GET-is-sent-again.patch)
# nextcloud does not strive to establish trust paths
# https://github.com/nextcloud/desktop/issues/8336
validpgpkeys=(A26B951528EA1BA1678C7AE5D406C75CEE1A36D6  # https://github.com/camilasan
              42E775EAA3E47F9E0D5CDB0E00819E3BF4177B28  # https://github.com/misch7
              17166A5275C5FA6F1A48FD78074BBBCB8DECC9E2  # https://github.com/er-vin
              0739B11EDA696A3616666F6AE04221E85C5BB816  # https://github.com/allexzander
              267BF70F7905C2723B0243267D0F74F05C22F553  # https://github.com/mgallien
              3A877D9A896A057948059DEDAD2C27357B2CB11D  # https://github.com/FlexW
              F9A1527B9A2A709350A53ED72A6140D57BE5BB5A  # https://github.com/nilsding
              9E316195095175B8F035EB4FA2C0CF9EBA674764  # https://github.com/Aiiaiiio
              28058E3C68E6A78F20625720C839200C384636B0) # https://github.com/claucambra
sha256sums=('d45c2d8c035d2f290a4c942a6bae67d27214f3031f619e2ea59678183aa61dd7'
            '4527457abd592ff82cf82046081e3c7398c1707e2d47bb9f1167c197cf2bc079'
            '2b08ba83979b3d618c72171f9ce23feb1cee2f711a1816cfeebc305511debb66'
            '85d6a725fb0c9ca2c56d30a281c1c919ab44f5b9d2596bd95290ec2f97eedcbc')

prepare() {
	# tmpdir for check()
	mkdir -p tmpdir
	cd $_pkgname
	# Fix build failure due to missing include: https://github.com/nextcloud/desktop/pull/11456
	git apply "${srcdir}/0001-fix-tray-include-QFileInfo-in-asyncimageresponse.cpp.patch"
	# Fix test failure due to screen size/font assumptions: https://github.com/nextcloud/desktop/pull/11457
	git apply "${srcdir}/0001-test-tray-give-TrayAccountMenuQtTest-a-fixed-1920x10.patch"
	# Downloads retried after a dropped connection were appended to the partial temporary file: https://github.com/nextcloud/desktop/issues/11229
	git apply "${srcdir}/0001-fix-propagatedownload-start-the-body-over-when-a-GET-is-sent-again.patch"
	# Monkey patch that disables bulk upload capability which causes infinite
	# loops for many server/client combos. Feature is also disabled by default on
	# server end in v23.0.3 because it was so problematic. This can abe re-enabled
	# when underlying bug squashed:
	# https://github.com/nextcloud/desktop/issues/5726
	sed -i \
		-e '/bulkupload/s/return _.*;$/return false;/' \
		src/libsync/capabilities.cpp
	# Disable tests that touch on disabled feature
	sed -i \
		-e '/SyncEngine/s/^/#/' \
		-e '/Capabilities/s/^/#/' \
		-e '/SecureFileDrop/s/^/#/' \
		test/CMakeLists.txt
}

build() {
	# TODO: fix installation of PDF and HTML documents
	local cmake_options=(
		-B build
		-S $_pkgname
		-D CMAKE_BUILD_TYPE=None
		-D CMAKE_INSTALL_PREFIX=/usr
		-D WITH_CRASHREPORTER=ON
		-D BUILD_UPDATER=OFF
		-D UNIT_TESTING=ON
		-D PLUGINDIR=lib/qt6/plugins
	)

	cmake "${cmake_options[@]}"
	cmake --build build
}

check() {
	cd build
	# Tests fail if $TMPDIR is too small; specify an alternative for machines
	# with a small /tmp partition.
	# Use UTC as TestCookies is sensitive to the timezone
	# https://github.com/nextcloud/desktop/blob/v3.2.2/test/testcookies.cpp#L24
	env \
	  QT_QPA_PLATFORM=offscreen \
	  TMPDIR="$srcdir/tmpdir" \
	  TZ=UTC \
	  ARGS="--rerun-failed --output-on-failure" \
	make test
}

package() {
	cd build
	make DESTDIR="$pkgdir" install
}

