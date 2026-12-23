# Maintainer: Andrea Richiardi <a.richiardi.work at gmail dot com>

# Patched NVIDIA open kernel modules: consumer-GPU P2P over PCIe BAR1 / NVLink.
# Fork: aikitoria/open-gpu-kernel-modules. It replaces nvidia-open-dkms.
#

pkgname=nvidia-open-p2p-dkms
pkgver=620.85.02
pkgrel=1
pkgdesc='NVIDIA open kernel modules patched for consumer GPU P2P (PCIe BAR1 / NVLink)'
arch=('x86_64' 'aarch64')
url='https://github.com/aikitoria/open-gpu-kernel-modules'
license=('MIT AND GPL-2.0-only')
depends=('dkms' "nvidia-utils=$pkgver")
provides=('nvidia-open-dkms' 'nvidia-open' 'nvidia-dkms' 'NVIDIA-MODULE')
conflicts=('nvidia-open-dkms' 'nvidia-open' 'nvidia-dkms' 'nvidia')
options=('!strip' '!debug')

# The fork publishes per-driver branches (<pkgver>-p2p), so a moving branch or
# tag would break the checksum. Pin the exact commit instead.
_commit=1650e67d6798b88b5184099716002356ea450c9c

source=("$pkgname-$pkgver.tar.gz::https://github.com/aikitoria/open-gpu-kernel-modules/archive/$_commit.tar.gz"
	'dkms.conf')
sha256sums=('4b35ed04b671ae9e197f0a8e73f5a9eead140b35833b670d36690f016c2bb90f'
	'aee9a84dcbff66f6db644724bb29818a0747c388cb5d2de3a9b00d794a0f30f2')

package() {
	local _src="open-gpu-kernel-modules-$_commit"
	local _dst="$pkgdir/usr/src/$pkgname-$pkgver"

	install -dm755 "$_dst"
	cp -a "$_src/." "$_dst/"
	# The upstream tree ships a template dkms.conf under kernel-open/; the real
	# one for this package lives at the source root. Drop the template.
	rm -f "$_dst/kernel-open/dkms.conf"
	install -Dm644 dkms.conf "$_dst/dkms.conf"
	install -Dm644 "$_src/COPYING" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
