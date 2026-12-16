# Maintainer: SelfRef <arch@selfref.dev>
# Contributor: Frank Tackitt <frank@tackitt.net>
# Contributor: boltgolt <boltgolt@gmail.com>
# Contributor: Raymo111 <hi@raymond.li>
# Contributor: Kelley McChesney <kelley@kelleymcchesney.us>

_pkgbase=howdy
_models_commit=fd81b6308a6a73d4ce08859eb2f4b628a21e27a2
pkgname="$_pkgbase"
pkgver=3.0.2
pkgrel=2
pkgdesc="Windows Hello style facial authentication for Linux"
arch=('x86_64')
url="https://github.com/boltgolt/howdy"
license=('MIT')
depends=('libinih' 'libevdev' 'pam' 'python' 'python-dlib' 'python-opencv')
makedepends=('git' 'meson' 'ninja')
backup=('etc/howdy/config.ini')
install=howdy.install
source=(
	"howdy::git+https://github.com/boltgolt/howdy.git#tag=v$pkgver"
	"https://github.com/davisking/dlib-models/raw/$_models_commit/dlib_face_recognition_resnet_model_v1.dat.bz2"
	"https://github.com/davisking/dlib-models/raw/$_models_commit/mmod_human_face_detector.dat.bz2"
	"https://github.com/davisking/dlib-models/raw/$_models_commit/shape_predictor_5_face_landmarks.dat.bz2"
	"polkit-agent-helper-howdy.conf"
)
sha256sums=('39f7a2237e722c40c628ba4b1fac1acbc579af76021068563d16525aece19e7e'
            'abb1f61041e434465855ce81c2bd546e830d28bcbed8d27ffbe5bb408b11553a'
            'db9e9e40f092c118d5eb3e643935b216838170793559515541c56a2b50d9fc84'
            '6e787bbebf5c9efdb793f6cd1f023230c4413306605f24f299f12869f95aa472'
            '2283fc4684751caa41e87023755bba5c3468475b6ed632b13a4ac6e9c748c512')

prepare() {
	# Stale build dirs break after meson upgrades
	rm -rf build
}

build() {
	arch-meson "$_pkgbase/howdy" build
	meson compile -C build
}

package() {
	meson install -C build --destdir "$pkgdir"

	# Meson skips the config when one already exists on the build host
	install -Dm644 "$_pkgbase/howdy/src/config.ini" "$pkgdir/etc/howdy/config.ini"
	install -Dm644 "$_pkgbase/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
	install -Dm644 *.dat -t "$pkgdir/usr/share/dlib-data"

	# Workaround for polkit 127+ breaking howdy (boltgolt/howdy#1077)
	install -Dm644 polkit-agent-helper-howdy.conf \
		"$pkgdir/usr/lib/systemd/system/polkit-agent-helper@.service.d/10-howdy.conf"
}
