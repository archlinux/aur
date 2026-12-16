# Maintainer: Fermín Olaiz <fermin@olaiz.net>

pkgname=hpsahba-dkms
_targetkernelver=6.18
# Pin kernel sources to a stable tag: the linux-X.Y.y branch moves and breaks checksums
_kerneltag=v6.18.68
pkgver=6.18.r41.0a57a52
pkgrel=3
pkgdesc="Patched hpsa driver enabling HBA mode on some HP Smart Array controllers (6.18 kernels, e.g. linux-lts)"
arch=('any')
url="https://github.com/im-0/hpsahba"
license=('GPL-2.0-only')
# The bundled hpsa sources are from ${_targetkernelver}.y; dkms.conf restricts the build to
# those kernels (BUILD_EXCLUSIVE_KERNEL) instead of pinning a kernel package here
depends=('dkms')
optdepends=('linux-lts-headers: build the module for linux-lts'
            'hpsahba: tool to enable/disable HBA mode on the controller')
makedepends=('git')
source=("${pkgname}::git+${url}.git#commit=0a57a528dd5cd52214df91e4e9efd197aaa07d68"
        "hpsa-${_kerneltag}.h::https://git.kernel.org/pub/scm/linux/kernel/git/stable/linux.git/plain/drivers/scsi/hpsa.h?h=${_kerneltag}"
        "hpsa-${_kerneltag}.c::https://git.kernel.org/pub/scm/linux/kernel/git/stable/linux.git/plain/drivers/scsi/hpsa.c?h=${_kerneltag}"
        "hpsa_cmd-${_kerneltag}.h::https://git.kernel.org/pub/scm/linux/kernel/git/stable/linux.git/plain/drivers/scsi/hpsa_cmd.h?h=${_kerneltag}"
)
sha256sums=('5afb2ac1c652f483b3c26fc6add1aa0adfcc6432f2be010bcc76fcf91cb343db'
            '250c9f7d47b511280d049faae15029a94e7da05a197573aabcd42f72ccb81920'
            '834d26fa3c6f159ab507dc04a51611bd5205fdcbe0289c95d5bd1fbdec427586'
            '421bde2da8b1cac0dcd09a317d6ebb1f28319dca484830991a58e4f8ef0ae34a')
pkgver() {
	cd "${srcdir}/${pkgname}"
	printf "%s.r%s.%s" "${_targetkernelver}" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
	# Work on copies: the downloads are symlinked into $srcdir and patching
	# them in place would corrupt the cached (checksummed) files
	local _f
	for _f in hpsa.c hpsa.h hpsa_cmd.h; do
		rm -f "${_f}"
		cp "${_f%.*}-${_kerneltag}.${_f##*.}" "${_f}"
	done

	for PATCH in "${pkgname}"/kernel/5.18-patchset-v2/*.patch; do
		patch --no-backup-if-mismatch -Np3 < "${PATCH}"
	done

	sed -i 's/PACKAGE_NAME=.*/PACKAGE_NAME="hpsahba"/' "${pkgname}"/contrib/dkms/dkms.conf
	echo "BUILD_EXCLUSIVE_KERNEL=\"^${_targetkernelver//./\\.}\\.\"" >> "${pkgname}"/contrib/dkms/dkms.conf
}

package() {
	for FILE in hpsa.c hpsa.h hpsa_cmd.h ${pkgname}/contrib/dkms/{dkms.conf,Makefile}; do
		install -Dm644 "${FILE}" -t "${pkgdir}/usr/src/hpsahba-1.0"
	done
}
