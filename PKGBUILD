# Maintainer: markusressel <mail+archlinuxaur@markusressel.de>
#
# This file is maintained in https://github.com/markusressel/fan2go/tree/master/packaging/aur/fan2go-git
# and published to the AUR with releasekit (see RELEASING.md). Don't edit it on the AUR directly.
pkgname=fan2go-git
pkgver=0.16.0.r465.g5fd4b9a
pkgrel=1
pkgdesc="A simple daemon providing dynamic fan speed control based on temperature sensors"
arch=('x86_64')
url="https://github.com/markusressel/fan2go"
license=('AGPL3')
depends=('glibc')
makedepends=('go' 'git')
optdepends=('lm_sensors: hwmon device detection with libsensors and /etc/sensors3.conf (loaded at runtime)'
            'libnotify: desktop notifications on errors'
            'nvidia-utils: NVIDIA GPU fan and temperature support')
provides=("fan2go")
conflicts=("fan2go")
install=fan2go.install
source=('git+https://github.com/markusressel/fan2go')
sha256sums=('SKIP')

pkgver() {
	cd "$srcdir/${pkgname%-git}"
	# without pre-release tags: pacman sorts 1.0.0.rc.1.r3.gabc1234 after 1.0.0.r0.gabc1234, so users who built it
	# wouldn't get the release
	git describe --long --tags --exclude '*-*' | sed 's/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
	cd "$srcdir/${pkgname%-git}"
	go mod tidy
	mkdir -p bin/
}

build() {
	cd "$srcdir/${pkgname%-git}"
	export CGO_CPPFLAGS="${CPPFLAGS}"
	# causes issues with nvml
	# export CGO_CFLAGS="${CFLAGS}"
	export CGO_CXXFLAGS="${CXXFLAGS}"
	# causes issues with nvml
	# export CGO_LDFLAGS="${LDFLAGS}"
	export GOFLAGS="-buildmode=pie -trimpath -ldflags=-linkmode=external -mod=readonly -modcacherw"
	make build VERSION="${pkgver}"
}

package() {
	cd "$srcdir/${pkgname%-git}"
	install -Dt ${pkgdir}/usr/bin -m755 bin/fan2go
	install -Dt ${pkgdir}/usr/lib/systemd/system/ -m644 fan2go.service
	# the user that cmd fans and sensors run as, pacman creates it with systemd-sysusers (the CI of a pull request
	# builds master, which may not have the file yet)
	if [ -f packaging/sysusers/fan2go.conf ]; then
		install -Dm644 packaging/sysusers/fan2go.conf "${pkgdir}/usr/lib/sysusers.d/fan2go.conf"
	fi
	install -Dt ${pkgdir}/usr/share/${pkgname%-git} -m644 fan2go.yaml
	install -Dt "${pkgdir}/usr/share/licenses/${pkgname}" -m644 LICENSE
}
