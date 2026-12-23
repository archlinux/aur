# Maintainer: chadsr <git at ross dot ch>

pkgname=openshell-vm-kernel
pkgver=6.18.68 # renovate: datasource=custom.openshellKernel depName=ai-openshell/packages
pkgrel=2
pkgdesc="Shared OpenShell guest kernel for desktop and Kubernetes microVMs"
arch=('x86_64' 'aarch64')
url='https://github.com/ai-openshell/sandbox-kernels'
license=('Apache-2.0' 'GPL-2.0-only')
makedepends=('bc' 'libelf' 'pahole' 'perl' 'python' 'zlib')
# TODO: move to release tags when available
_kernels_rev=747c7f6fd5a53a612bd25f8892389ed33a2b1666 # renovate: currentValue=1797454354
source=(
	"sandbox-kernels-$_kernels_rev.tar.gz::$url/archive/$_kernels_rev.tar.gz"
	"https://cdn.kernel.org/pub/linux/kernel/v${pkgver%%.*}.x/linux-$pkgver.tar.xz"
	"https://cdn.kernel.org/pub/linux/kernel/v${pkgver%%.*}.x/linux-$pkgver.tar.sign"
)
validpgpkeys=(
	'647F28654894E3BD457199BE38DBBDC86092693E'
	'E27E5D8A3403A2EF66873BBCDEA66FF797772CDC'
)
b2sums=('629d1b4f0ec812bfe9891206fc86474e3fb43de7fd82a1864020ca4ca55893bd25f14dba2c6692fc660d53f55b786b0c9028d318a641fb14dd73207ad8079e28'
        '9bb924b42a3f8197ad16d80d6cc83039f2560840f7d0b655b9023a65736ffb40cedf6f833b7b482347055a75915207e60d13e3ca061adf2b9c2c3179f05183e8'
        'SKIP')

# https://docs.kernel.org/kbuild/reproducible-builds.html
export KBUILD_BUILD_HOST=archlinux KBUILD_BUILD_USER=$pkgname
KBUILD_BUILD_TIMESTAMP="$(date -u${SOURCE_DATE_EPOCH:+d @$SOURCE_DATE_EPOCH})"
export KBUILD_BUILD_TIMESTAMP

_make() {
	make ARCH="$_arch" O="$PWD/kernel-build" "$@"
}

build() {
	cd "linux-$pkgver"
	# ARCH= as upstream passes it on every make call (nixpkgs kernel/common-flags.nix)
	local _arch
	case "$CARCH" in
		x86_64) _arch=$CARCH ;;
		aarch64) _arch=arm64 ;;
		*) echo "Unknown CARCH $CARCH" >&2; return 1 ;;
	esac
	# configured as sandbox-kernels does it: stock Linux, allnoconfig plus its fragments
	local _frags="../sandbox-kernels-$_kernels_rev"
	_frags=$(dirname "$_frags"/*/base.config)
	cat "$_frags"/{base,isolation,virtio,security,hardening,bpf,"$CARCH"}.config >kernel.config
	echo '# CONFIG_MODULES is not set' >>kernel.config # upstream's modules = false
	_make KCONFIG_ALLCONFIG="$PWD/kernel.config" allnoconfig
	local _left
	_left=$(grep '^CONFIG_' kernel.config | grep -vxFf kernel-build/.config || true)
	[[ -z $_left ]] || {
		echo "kernel config dropped: $_left" >&2
		return 1
	}
	! sed -n 's/^# \(CONFIG_.*\) is not set$/\1=/p' kernel.config |
		grep -qFf - kernel-build/.config || {
			echo "kernel config enables a ruled-out option" >&2
			return 1
		}
	_make oldconfig </dev/null
	# upstream's targets; "all" also builds dtbs on aarch64 and skips scripts_gdb
	local _image=bzImage
	[[ $CARCH == aarch64 ]] && _image=Image
	_make "$_image" scripts_gdb
}

package() {
	cd "linux-$pkgver"
	# openshelld takes bzImage (x86_64) or an uncompressed Image (aarch64)
	local _image=arch/x86/boot/bzImage
	[[ $CARCH == aarch64 ]] && _image=arch/arm64/boot/Image
	install -Dm0644 "kernel-build/$_image" "$pkgdir/usr/lib/openshell/vm-kernel"
	install -Dm0644 COPYING "$pkgdir/usr/share/licenses/$pkgname/COPYING"
}
