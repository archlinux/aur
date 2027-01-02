# Maintainer: hyperpuncher
pkgname=stable-diffusion.cpp-cuda-bin
pkgver=1355.0f73299
pkgrel=1
pkgdesc='Stable Diffusion in pure C/C++ with bundled NVIDIA CUDA 12 runtime'
arch=('x86_64')
url='https://github.com/leejet/stable-diffusion.cpp'
license=(
	'MIT'
	'BSD-3-Clause'
	'Apache-2.0'
	'GPL-3.0-or-later WITH GCC-exception-3.1'
	'LicenseRef-NVIDIA-CUDA'
)
depends=('glibc' 'libgcc' 'libstdc++' 'nvidia-utils')
provides=('stable-diffusion.cpp')
conflicts=('stable-diffusion.cpp')
options=('!strip' '!debug')
_release="master-${pkgver/./-}"
_commit="${pkgver#*.}"
source_x86_64=("${url}/releases/download/${_release}/sd-master-${_commit}-bin-Linux-Ubuntu-24.04-x86_64-cuda12.zip")
sha256sums_x86_64=('1f36a2b66b132980592e466e4c4e16ddf8f2bd71effbb837b8c488bc26847588')

package() {
	# Keep binaries and bundled CUDA 12 / ggml / libgomp libraries together for $ORIGIN RPATHs.
	install -dm755 "${pkgdir}/usr/lib/${pkgname}" "${pkgdir}/usr/bin"
	install -m755 -t "${pkgdir}/usr/lib/${pkgname}" "${srcdir}/sd-cli" "${srcdir}/sd-server"
	cp -a "${srcdir}"/lib*.so* "${pkgdir}/usr/lib/${pkgname}/"
	ln -s "../lib/${pkgname}/sd-cli" "${pkgdir}/usr/bin/sd-cli"
	ln -s "../lib/${pkgname}/sd-server" "${pkgdir}/usr/bin/sd-server"
	install -Dm644 -t "${pkgdir}/usr/share/licenses/${pkgname}" "${srcdir}"/*.txt
}
