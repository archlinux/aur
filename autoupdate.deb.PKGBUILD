# Maintainer: Moses Narrow <moe_narrow@use.startmail.com>
source PKGBUILD
# autoupdate-only rebuild: skywire-update checksum-mismatch fix (a99eda3)
pkgrel=2
pkgname=skywire-autoupdate
_pkgname=${pkgname}
pkgdesc="Skywire auto-updater: installs the latest develop binary daily (or builds from source) - debian package"
_pkgver=${pkgver}
_pkgrel=${pkgrel}
arch=('any')
_pkgarch='all'
url="https://github.com/skycoin/skywire"
makedepends=('dpkg')
depends=()
_debdeps="skywire-bin, curl, zstd"
_debsuggests="golang"

build() {
	#create the DEBIAN/control file
	_msg2 "Creating DEBIAN/control file for ${_pkgarch}"
	echo "Package: ${_pkgname}" > ${srcdir}/${_pkgarch}.control
	echo "Version: ${_pkgver}-${_pkgrel}" >> ${srcdir}/${_pkgarch}.control
	echo "Priority: optional" >> ${srcdir}/${_pkgarch}.control
	echo "Section: web" >> ${srcdir}/${_pkgarch}.control
	echo "Architecture: ${_pkgarch}" >> ${srcdir}/${_pkgarch}.control
	echo "Depends: ${_debdeps}" >> ${srcdir}/${_pkgarch}.control
	echo "Suggests: ${_debsuggests}" >> ${srcdir}/${_pkgarch}.control
	echo "Maintainer: Skycoin" >> ${srcdir}/${_pkgarch}.control
	echo "Description: ${pkgdesc}" >> ${srcdir}/${_pkgarch}.control
	cat ${srcdir}/${_pkgarch}.control

	#create the postinstall script
	echo '#!/bin/bash
	# Create unprivileged build user
	if ! id skywire-build &>/dev/null; then
		useradd -r -m -d /var/lib/skywire-build -s /usr/sbin/nologin skywire-build
	fi
	# Add to docker group if docker is installed
	if getent group docker &>/dev/null; then
		usermod -aG docker skywire-build 2>/dev/null || true
	fi
	systemctl daemon-reload
	systemctl enable --now skywire-update.timer
' > ${srcdir}/postinst.sh
}

package() {
  _debpkgdir="${_pkgname}-${pkgver}-${_pkgrel}-${_pkgarch}"
  _pkgdir="${pkgdir}/${_debpkgdir}"
  _systemddir="etc/systemd/system"

  mkdir -p "${_pkgdir}/usr/bin"
  mkdir -p "${_pkgdir}/${_systemddir}"

  _msg2 "Installing scripts"
  install -Dm755 "${srcdir}/../skywire-update" "${_pkgdir}/usr/bin/skywire-update"
  install -Dm755 "${srcdir}/../skywire-docker-update" "${_pkgdir}/usr/bin/skywire-docker-update"

  _msg2 "Installing systemd services and timers"
  install -Dm644 "${srcdir}/../skywire-update.service" "${_pkgdir}/${_systemddir}/skywire-update.service"
  install -Dm644 "${srcdir}/../skywire-update.timer" "${_pkgdir}/${_systemddir}/skywire-update.timer"
  install -Dm644 "${srcdir}/../skywire-docker-update.service" "${_pkgdir}/${_systemddir}/skywire-docker-update.service"
  install -Dm644 "${srcdir}/../skywire-docker-update.timer" "${_pkgdir}/${_systemddir}/skywire-docker-update.timer"

  _msg2 "Installing control file and postinst script"
  install -Dm755 ${srcdir}/${_pkgarch}.control ${_pkgdir}/DEBIAN/control
  install -Dm755 ${srcdir}/postinst.sh ${_pkgdir}/DEBIAN/postinst

  _msg2 "Creating the debian package"
  cd $pkgdir
  if command -v tree &> /dev/null ; then
    _msg2 'package tree'
    tree -a ${_debpkgdir}
  fi
  dpkg-deb --build -z9 ${_debpkgdir}
  mv *.deb ../../
  #clean up manually just in case
  rm -rf ${srcdir}
  #exit so the arch package doesn't get built
  exit
}

_msg2() {
	(( QUIET )) && return
	local mesg=$1; shift
	printf "${BLUE}  ->${ALL_OFF}${BOLD} ${mesg}${ALL_OFF}\n" "$@"
}
sha256sums=('40c80ccce9e89ae559050b943be1f09d905476c614a72d74fac2a58c821ac058'
            '00da5a9afdf5a8c7033978d2074039ba1ff7bc7a7221fbd278eb1270bdeb8eae'
            'c74e72d1d9484fd91d9a67a64bfc92a811bba0f99e5d216cc2aac0aa830a7555'
            'ec24750a99f5cda8d8a8dc94743943218e1b2088c2b2c7dc1644ee78d954fe7e'
            'a6941680b5858ca3e0c85d9bf5824455a0c95524b61e42352462f2abbb750495'
            '748c4b8932eaf039c207811e68af8add3056fba8f14c3087157baf162c1b5fcd'
            '74bf6258bc2453a12c8c778869f4f042368596babaa594dcb3096013a5dc8f32'
            'b2be9ad04aece39759299c2333c51e81bf543fb7a6ee8f52046d499003cadf83'
            '2e0daf72fffbf81e9aa65ba0818195f9d3d43c6eb3f4656f40a4cf2f204aba4a'
            '78e80a8272d3d3fb952e249b88a55514bb419f8f9b0dc3335a9ca1d6ae01c5c5'
            '57740e8fecb39e4e4af2714214cadff6325868cf6846d9a2de4e998d8a0463e2'
            'ea6001f9dea428a6bd877676b42a2c7d6acdd36124eab2ec9d980645a55a115c'
            '0a24b82c6ac7775b541af426912091fecb34ad5cd9e741a8c6de3ac1c0ee3218'
            '03ee60eecd19c5d5260f3ae40f535c20488f045fea2f8d72d76f2778b6470809'
            'a7b8ae8fdd1c0410402cb732a2c5adc5c8dc948f5f8721efa08a77bf1b9216cb'
            '5181895a720e1db40026d970be311b4410f3bc45752f833652844d84c73cb54e'
            'c491d695a747478f4960d1ae56244c3398499a16a3fd424d4b753a661887a0ce'
            'ed0991212a18eaf62326c31a50009f9772f241781195eef6bf486bc8a9cf6807'
            'c78f1404b73181334da4c7bf973f757967f70f5353fa41c970167af3d56ba09f'
            '60cd97d7ff821f793de68f38aad4468fc83fcddf31449397227d16a746cc8a92'
            '2f1511abbd2b42f4bfebf2a872295de5992fe98d81163ac9ab7744d61608af5e')
