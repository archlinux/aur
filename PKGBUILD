# Maintainer: QiE2035 <qie2035@qq.com>
# Upstream:   https://github.com/D3MY-1/tscsync  (MIT, Copyright (c) 2026 D3MY)
#
# tscsync.c and LICENSE are vendored byte-identical to upstream commit
# 0a5a8052bd691be4599b3b63b9cff2ec81fbb387. Upstream has no tags or releases, so
# vendoring keeps the build offline and immune to an upstream force-push or
# deletion; refresh the two files by hand when you deliberately follow a newer
# upstream commit (and update _commit/sha256sums with them).
#
# This package is the runtime/MSR variant: unlike aur/tscsync (a UEFI pre-boot
# driver that only knows GRUB/systemd-boot/rEFInd), it works under any boot
# loader, because it synchronises the TSCs from userspace at boot and after
# resume, and leaves the bootloader untouched.

pkgname=tscsync-msr
_commit=0a5a8052bd691be4599b3b63b9cff2ec81fbb387
pkgver=r4.${_commit:0:7}
pkgrel=1
pkgdesc="Userspace TSC synchroniser for the firmware TSC warp (MSR 0x10), with boot and resume units"
arch=('x86_64')
url="https://github.com/D3MY-1/tscsync"
license=('MIT')
depends=('glibc' 'bash' 'systemd')
makedepends=('gcc')
install="$pkgname.install"
source=("tscsync.c"
        "LICENSE"
        "tscsync-msr.service"
        "tscsync-msr-resume.service"
        "tscsync-msr-apply"
        "tscsync-msr-limine.conf"
        "refresh-limine"
        "60-tscsync-msr-limine.hook"
        "tscsync-msr-check")
sha256sums=('f5268f9c16e99d3b05920fde693e38cb02aaab7070b2aa2f48b65e225b1171cc'
            '44fc32e7cd8e3be612942add1d21f63033121a2d44b3ddb2cecf3bdd1a421167'
            'c176cf49dcca17b12bc80e2cd5bdb69473d5685d450884bc231806c48f81c6fe'
            '3cc1eaddc1f5abdb460b97ec0afbf218fab1567277478b63a3bbd4c4c4f6c513'
            'e90b969c4c85f8f0076db3cdd09498e72aa53131dfc127c7e1e16f0bee6534f1'
            '7b7a3b2df14c9c49ad1776e0dd4221883e15fd2417cf40b72a860aa3e9a4f5d3'
            '217712a1179260b97b44b0123fa73edfb8f21123ed3924f7a750c564011f106a'
            'be33b11eee997e01a6885af637ead74dbff473dd4f830c15095e049d201f7bd6'
            '01f3deef7a80036b17a17dac632a899d528804fc116d05c0716ec80ed90f263a')

build() {
	cd "$srcdir"
	gcc $CFLAGS -pthread -o tsc-sync tscsync.c $LDFLAGS
}

check() {
	cd "$srcdir"
	# No arguments must print the usage string and exit non-zero.
	./tsc-sync >/dev/null 2>&1 && { echo "tsc-sync exited 0 without arguments" >&2; return 1; }
	return 0
}

package() {
	install -Dm755 "$srcdir/tsc-sync"                "$pkgdir/usr/bin/tsc-sync"
	install -Dm755 "$srcdir/tscsync-msr-check"       "$pkgdir/usr/bin/tscsync-msr-check"
	install -Dm755 "$srcdir/tscsync-msr-apply"       "$pkgdir/usr/lib/tscsync-msr/apply"
	install -Dm755 "$srcdir/refresh-limine"          "$pkgdir/usr/lib/tscsync-msr/refresh-limine"

	install -Dm644 "$srcdir/tscsync-msr.service"        "$pkgdir/usr/lib/systemd/system/tscsync-msr.service"
	install -Dm644 "$srcdir/tscsync-msr-resume.service" "$pkgdir/usr/lib/systemd/system/tscsync-msr-resume.service"

	install -Dm644 "$srcdir/60-tscsync-msr-limine.hook" "$pkgdir/usr/share/libalpm/hooks/60-tscsync-msr-limine.hook"
	install -Dm644 "$srcdir/tscsync-msr-limine.conf"    "$pkgdir/usr/share/tscsync-msr/limine-entry.conf"
	install -Dm644 "$srcdir/LICENSE"                    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
