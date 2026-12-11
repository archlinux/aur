# Maintainer: Moses Narrow <moe_narrow@use.startmail.com>
# Debian package of tinygo.PKGBUILD. There is no riscv64 TinyGo build.
_archsuffix='-tinygo'
source cc.deb.PKGBUILD
pkgname=skywire-tinygo-bin
pkgdesc="Skywire built with TinyGo (experimental). Skycoin.com. Debian package"
# 1.3.118 has no linux-386 TinyGo build. Restore i386 next release.
_pkgarches=('amd64' 'arm64' 'armhf' 'armel')
_debconflicts='skywire-bin'
_tgsource=("${source_x86_64[@]}" "${source_aarch64[@]}" "${source_armv7[@]}" "${source_arm[@]}")
source=("${_source[@]}" "${_tgsource[@]}")
noextract=("${_tgsource[@]}")
unset source_x86_64 source_i686 source_aarch64 source_armv8 source_arm source_armv7 source_armv7l source_armv7h source_riscv64
unset sha256sums_x86_64 sha256sums_i686 sha256sums_aarch64 sha256sums_armv8 sha256sums_arm sha256sums_armv7 sha256sums_armv7l sha256sums_armv7h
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
            '2f1511abbd2b42f4bfebf2a872295de5992fe98d81163ac9ab7744d61608af5e'
            '8ccf91c3fbdbc172554acd018a820f6c96bd7b0b014020411d57e2d18a929526'
            '4fa6fa21f535d93ec737c64a2fa4da37a502eadef1a263cffb50536d97b25c80'
            '36660fd47a3c94eb09b9cc354d55792b817d851278996ac4e49dd173f7fbbb68'
            '8c4d81a4ea1d16265947eb768faeca1f5a9dffc45e2adb5e87ed1f62a7a15c3e'
            'ca5f77e3f527fdcc87b7424a6156cc1569825451115fec34c8a747f1d32eafe6')
