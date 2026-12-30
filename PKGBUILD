# Maintainer: chadsr <git at ross dot ch>

pkgname=openshell-vm-kernel
pkgver=6.18.71 # renovate: datasource=custom.openshellKernel depName=ai-openshell/packages
pkgrel=2
pkgdesc="Shared OpenShell guest kernel for desktop and Kubernetes microVMs"
arch=('x86_64' 'aarch64')
url='https://github.com/ai-openshell/sandbox-kernels'
license=('Apache-2.0' 'GPL-2.0-only')
makedepends=('bc' 'libelf' 'pahole' 'perl' 'python' 'zlib')
_kernels_rev=293706456f0462592cb152e9f628d9a70e2cbbbf # renovate: currentValue=1798464409
source=(
	"sandbox-kernels-$_kernels_rev.tar.gz::$url/archive/$_kernels_rev.tar.gz"
	"https://cdn.kernel.org/pub/linux/kernel/v${pkgver%%.*}.x/linux-$pkgver.tar.xz"
	"https://cdn.kernel.org/pub/linux/kernel/v${pkgver%%.*}.x/linux-$pkgver.tar.sign"
)
validpgpkeys=(
	'647F28654894E3BD457199BE38DBBDC86092693E'
	'E27E5D8A3403A2EF66873BBCDEA66FF797772CDC'
)
b2sums=('f21c80db9721a018164f0e4c7ae41177b4f844e9c0dc0fda9916b9043e47b6c616105f7f125784f741a51048c81c36117f2efe9d8bb9c0d4cf29d4ee2239e3f9'
        'c61223db9105770892387d90fcb46bb5e796f92482a953ad01bb186115a32ba5ee393fa8c342bc60d8141a4a4117655837c905ded0235039a2036bf04f9f7743'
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
	[[ $CARCH == aarch64 ]] || grep -q '^CONFIG_KERNEL_GZIP=y' kernel-build/.config || {
		echo "CONFIG_KERNEL_GZIP is not set (the VM driver requires a gzip payload)" >&2
		return 1
	}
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
