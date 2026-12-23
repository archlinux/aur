# Maintainer: Andrea Cattaneo <aur at runme dot sh>
# Contributor: Bart De Vries <bart at mogwai dot be>

pkgname=snapcast-git
_pkgname=snapcast
_snapweb_version=0.9.3
pkgver=0.35.0.r35.g8425cd33
pkgrel=1
pkgdesc="Synchronous multi-room audio player"
arch=('x86_64' 'armv6h' 'armv7h' 'aarch64')
url="https://github.com/snapcast/snapcast"
license=('GPL-3.0-or-later')
depends=(alsa-lib avahi libvorbis libogg flac opus expat libsoxr libpulse libpipewire openssl
         glibc libgcc libstdc++)
makedepends=(git cmake boost)
optdepends=("python-websocket-client: stream plugin script"
            "python-mpd2: stream plugin script"
            "python-musicbrainzngs: stream plugin script"
            "python-requests: stream plugin script"
            "python-gobject: mpd plugin support"
            "python-dbus: mpd plugin support"
            "python-plexapi: plex plugin support")
provides=("snapcast=${pkgver}")
conflicts=("snapcast")
install="snapcast.install"
backup=('etc/default/snapserver' 'etc/default/snapclient' 'etc/snapserver.conf')
source=("${_pkgname}::git+${url}.git#branch=develop"
        "snapweb-${_snapweb_version}.zip::https://github.com/snapcast/snapweb/releases/download/v${_snapweb_version}/snapweb.zip"
        "snapcast.sysusers"
        "snapcast.tmpfiles"
        "snapcast.install")
noextract=("snapweb-${_snapweb_version}.zip")
sha256sums=('SKIP'
            'cc258df98b8c474ea19048bc84c0c2e2c5fbc3b0856aef03a838f3a4489fa4c7'
            '9fe6e9e07adb77f555a617b772e6d01e098e1dfaad1e8075e03a7d7ba76141de'
            'e8c3441c4ca646a9b66d61355e90862fd3481562ae3b4e0a4bc1c978464ae2c7'
            '23a0390774279f8c5d02d3307cfb67f2e9360f42704bb4f13d8c43e091fe997f')

pkgver() {
    cd "${_pkgname}"
    git describe --long --tags | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
    # the snapcast repository only ships a placeholder page for snapweb
    mkdir -p snapweb
    bsdtar -xf "snapweb-${_snapweb_version}.zip" -C snapweb
}

build() {
    # keep build paths out of the binaries (assertions and logging use __FILE__)
    CXXFLAGS+=" -ffile-prefix-map=${srcdir}/="

    cmake -B build -S "${_pkgname}" \
          -DCMAKE_BUILD_TYPE=None \
          -DCMAKE_INSTALL_PREFIX=/usr \
          -DCMAKE_INSTALL_SYSCONFDIR=/etc \
          -DBUILD_WITH_PULSE=ON \
          -DBUILD_WITH_PIPEWIRE=ON \
          -DSNAPWEB_DIR="${srcdir}/snapweb" \
          -Wno-dev
    cmake --build build
}

package() {
    DESTDIR="${pkgdir}" cmake --install build

    cd "${_pkgname}"

    # plug-ins (cmake installs only some of them)
    install -Dm755 server/etc/plug-ins/*.py -t "${pkgdir}/usr/share/snapserver/plug-ins/"

    # systemd units and their environment files
    local _name
    for _name in snapserver snapclient; do
        install -Dm644 "extras/package/debian/${_name}.service" "${pkgdir}/usr/lib/systemd/system/${_name}.service"
        install -Dm644 "extras/package/debian/${_name}.default" "${pkgdir}/etc/default/${_name}"
    done

    install -Dm644 "${srcdir}/snapcast.sysusers" "${pkgdir}/usr/lib/sysusers.d/snapclient.conf"
    install -Dm644 "${srcdir}/snapcast.tmpfiles" "${pkgdir}/usr/lib/tmpfiles.d/snapclient.conf"

    # documentation and example control scripts
    install -d "${pkgdir}/usr/share/doc/${pkgname}/control"
    cp -R doc/* changelog.md "${pkgdir}/usr/share/doc/${pkgname}/"
    cp -R control/* "${pkgdir}/usr/share/doc/${pkgname}/control/"
}
