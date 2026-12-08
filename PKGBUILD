# Maintainer: Maciej Borzecki <maciek.borzecki@gmail.com
pkgname=image-garden
pkgver=0.8.1
pkgrel=2
pkgdesc="Tool for creating test virtual machines"
arch=(any)
url="https://gitlab.com/zygoon/image-garden"
license=('Apache-2.0')
groups=()
depends=('xorriso' 'edk2-ovmf' 'qemu-system-x86' 'qemu-system-aarch64' 'whois' 'wget' 'xz' 'virtiofsd')
optdepends=('qemu-system-ppc' 'qemu-system-riscv' 'qemu-system-s390x')
makedepends=('shellcheck' 'python' 'dash' 'qemu-img' 'mypy')
provides=()
conflicts=()
replaces=()
backup=()
options=()
install=
source=(
	"$pkgname-$pkgver.tar.bz2::https://gitlab.com/zygoon/${pkgname}/-/archive/v${pkgver}/image-garden-v${pkgver}.tar.bz2"
	"0001-tests-fix-shellcheck-warnings-the-Arch-build-trips-on.patch"
	"0002-tests-exercise-only-curl-in-the-pkgproxy-guest-shell-check.patch"
)
noextract=()
sha256sums=('8c7bfb1958c87aac40ac0bc29ea1d895b1504e107714a154f3e5170398174c91' 'e449d5dd1f46c32910a2abeb631abaed7f8d36142854cb9eaa583589592145f2' '132507302c5cc53c8ea8ce02344b2687ed24d9567b285bb60ca32bf126be9afe')

prepare() {
	cd "$pkgname-v$pkgver"

	for name in "${source[@]}"; do
		if [[ "${name%.patch}" == "$name" ]]; then
			# not a patch
			continue
		fi
		msg2 "applying $name"
		patch -p1 -i "$srcdir/$name"
	done
}

build() {
	cd "$pkgname-v$pkgver"
	make
}

check() {
	cd "$pkgname-v$pkgver"
	make check
}

package() {
	depends=(
		'make'
		'cdrtools'
		'qemu-img'
		'qemu-system-x86'
		'qemu-system-aarch64'
		'edk2-ovmf'
		'wget'
		'whois'
	)

	cd "$pkgname-v$pkgver"
	make DESTDIR="$pkgdir/" prefix=/usr install
}
