# Maintainer: Stephan Düsterhaupt <me at stephanduesterhaupt dot de>
# Maintainer: Ivo Noack <ivo at insonic dot de>
#
# CUDA Toolkit 13.0 (side-by-side package, installs to /opt/cuda).
# Local changes against the Arch "cuda" package:
#   - host compiler pinned to gcc15 (NVCC_CCBIN in cuda.sh, bin/gcc and bin/g++ links)
#   - rsqrt/rsqrtf noexcept(true) patch for glibc >= 2.41 (fixed upstream in CUDA 13.2)
#   - pkg-config files installed with mode 0644
#   - /usr/local/cuda link created via tmpfiles.d instead of the package payload
# Tested on: Arch Linux x86_64, RTX 3070 (sm_86), driver 580.126.
# Build needs ~4 GB for the runfile plus a few GB extraction space in $srcdir.

pkgname=cuda-13.0
pkgver=13.0.3
_driverver=580.126.20
_reqdriverver=580.126
pkgrel=1
pkgdesc="NVIDIA's GPU programming toolkit"
arch=('x86_64')
url="https://developer.nvidia.com/cuda-zone"
license=('custom:NVIDIA')
depends=('gcc-libs'  'gcc15' "opencl-nvidia>=${_reqdriverver}" "nvidia-utils>=${_reqdriverver}")
conflicts=('cuda' 'cudnn' 'cuda-12.5')
replaces=('cuda-toolkit' 'cuda-sdk')
provides=('cuda-toolkit' 'cuda-sdk' 'cuda=13.0')
optdepends=('gdb: for cuda-gdb'
            'java-runtime=8: for nsight and nvvp')
options=(!strip staticlibs)
install=cuda.install
source=(https://developer.download.nvidia.com/compute/cuda/${pkgver}/local_installers/cuda_${pkgver}_${_driverver}_linux.run
        cuda.sh
        cuda.conf
        cublas.pc
        cuda.pc
        cudart.pc
        cufft.pc
        cufftw.pc
        curand.pc
        cusolver.pc
        cusparse.pc
        nppc.pc
        nppial.pc
        nppicc.pc
        nppidei.pc
        nppif.pc
        nppig.pc
        nppim.pc
        nppist.pc
        nppisu.pc
        nppitc.pc
        npps.pc
        nvidia-ml.pc
        nvjpeg.pc
        nvrtc.pc
        nvtx3.pc)
sha512sums=('3191ef9eec0725da613987e09292d92d0fb809137691fdb3321aa8f4082389017686a7705d1954b6b64b9a152f740e4dc5144f7fab2f4f4c441986620b20cc74'
            'ca8d7668f9c71c8447e46a373eddd0fa8aea14a36921343c515c859cccd8c662c67fec0b9a60c82b34fb63b84a91d4ff4a050b05ad411312d972f93e9625a116'
            '714d973bc79446f73bebe85306b3566fe25b554bcbcba2fcbe76709a3eca71fb5d183ab4da2d3b5e9326cb9cd8d13a93f6d4a005ea5a41f7ef8e6c6e81e06b5e'
            '14fa55d0c2b90e375f9e932941e9bd1153d6bc1486e17062664e6790576f1891ccb85e8ec5d44085c829ffcedfc5e5c0c88f864c512ed49f450bce3d483431a8'
            '83c6c7a5f95486c2a9d71cb2f19269c02e580d1e8a479a94c0e7837e5614f20d4b2603d2d07aa6d229fd44b29e09f8683a83d5f42d341605ae94614f332405ab'
            'ff33a6453b144a95a3aa9facb7c69fb412dd61983f49afd7597b743645799227047afe907930a9c9ad68b496bd551dfc03d81ef593766bf6eeac357c73cb865e'
            '12f153ad878578ea9b3fde3dd39630dcef40c4df19fe3d1fb19e348913a8468ec09214e3ac8e869b5e6f3939404d756e01ee1c37134165c822c74ade6073f98c'
            '8c60e3af7e08bdce393c90400e10fc64d24ac62853afcaa9809ce0ba86b0271e588c3b83abcb9c8f72572963817b7832cb6e6aac67b58cbd01b75dbfd1aedd59'
            '650e90d53e8a1bde6dac357fa4da2ba2043b34e0931a5a6738c203c344b46d8add89b811ea46bb70e6ddc3f25d918ec6f7beac282dc1aa696017e70c5498b268'
            '7f1e782e2cc25357a1449ffd9d34ad38d974e6c46c3f0d342aba77c7b795acede29200ce2d6f3af9086025f7160cb13c35786c1f52503e8db26d58a5b0084d93'
            'be2c1421c9b2477ba70ebeb5b085593c79e92214534bb77fbe7c8e8ad503e0ea5dbbdfdb2bd7671bc8f05238394bf84bd47e5d80843c778250bbe370b4d622fb'
            '6fafdc7303fdba9b4c7de7ee0c2c59990e4b312320c5873fb5b67c1501536fcaeb403a56385e10647617a048c96ce219a48c60e3f5a9342fcb95050a7ec8bc7f'
            'd40729f9ce5a511e717b0a84255e7d5f4437d15ca7fa349ee4f49bf6008f54f1a1c156ae6796701cb46ceb638ce7430f3b079850c93821dd880bc47d06e09b3e'
            'a35bb4127a4e25cd764620e660d2b0bd12989da22fc20cc294c851dba64a59ceae23dab81993f74823431e9f5b335518f237ac35922c3fd4f872d5f361b2fe11'
            '897488d13f2faeffbb1dac1228ac87aa477cdb16ce105aa7bf4b22a4dbe655c25af0007d3aae9d3d63282413da2b4baa7228eab3b4bd8b74be4f14e6777d814f'
            '5922527b234e47a1f16ba27ff900465a76b82957efbb293a1e7978b21cfcdbb3fa2c25a09cc014291d61e0d45deb9fd06db115bb08448c82390f5689f3e33f8f'
            '1341e25a38601c6d799ef9ca464dc290b5e598f9c55462e78705a1d348ee645861df83779ee7996d20af0296ff49ebb89d940b9c43e7f9127c44b5a99fd302f8'
            'bcf9504a64f56a3dc125c55c159f0725c47b824fb647f6cfaec0b927d6d32cabd1667335c8c7bdf64f1a0ed534ae1c76a310e9f34ec98d6968bb3d978b06138e'
            'e3f4b18653638670fd18422b6ce7cd66ff69a7c51e1582f380a32d58a38153b316ebfefe8781e078975dc3b399b4efbbcaa366cfd01ffe5f1e31c52fa8401617'
            'd85287abd41216d7b0273537fa94041fd07b16da35c52419e5401c9cf4f8b019f58fbca7c38363e2db73d184a35c72edef0cd535c0e55717656f1ac8be1ae520'
            'c02a741c0f5ec313859345594a172aae1f36a735a79131026dceb31ddebafccf88695c5848af224af7c3885a96d1b07198cca30f5411c4adbdb7093e91c0485a'
            'a016ae14fbd1264f53ac2c7d679ee5c0484afe1f609427a76539736919ea1ddb6f156aab2bdae61305d24bc70828b8f78f5d49b14798683a114bddcd459f5d8e'
            '39254780feb3d770d323655690dd12366818b3c13ce2fa68e404484ff2ede3721ff110cd2b581d7d473001389099a1b1a2c2410daa40f33f360e6c276e7ea0e4'
            '3c6632b47336454f2b7e69d3dbf9c8f765fe46093fd9249024ea3ba0e71c42f329c85c0928ca8a76aef4686a3964687ad1b5e979d55296629a20d5e48fa5ce8e'
            '495708353c5ffa52fbf7eebaff7d58ac168cd8d89016af7839bbe060cad1e1f9d498c6cac256315d7a2eaa60f82d9eb343ef9fef8cbab73e207d17501497c474'
            'f441d0d0c0e1dec7ab57cf0c38184b50b576a54b1af0646d88666b8eca4c2e2f9a9173fea1e03dc12765adad0a53af760d415610b986f73d481e2da626e3a13d')

prepare() {
  sh cuda_${pkgver}_${_driverver}_linux.run --target "${srcdir}" --noexec

  # Match glibc >= 2.41: add noexcept(true) to rsqrt/rsqrtf (fixed upstream in CUDA 13.2)
  _mf="${srcdir}/builds/cuda_crt/targets/x86_64-linux/include/crt/math_functions.h"
  sed -i -E 's/(__device_builtin__[[:space:]]+(double|float)[[:space:]]+(rsqrt|rsqrtf)\((double|float) x\));/\1 noexcept (true);/' "${_mf}"
  grep -q 'rsqrtf(float x) noexcept (true);' "${_mf}"
}

package() {
  cd "${srcdir}/builds"

  rm -rf NVIDIA*.run bin
  mkdir -p "${pkgdir}/opt/cuda/extras"
  mv integration nsight_compute nsight_systems EULA.txt "${pkgdir}/opt/cuda"
  for lib in *; do
    if [ -d "$lib" ]; then
      cp -r $lib/* "${pkgdir}/opt/cuda/"
    fi
  done

  # Host compiler: CUDA 13.0 supports up to GCC 15. nvcc picks these up from its
  # own bin directory; NVCC_CCBIN in cuda.sh points to the same compiler.
  ln -s /usr/bin/gcc-15 "${pkgdir}/opt/cuda/bin/gcc"
  ln -s /usr/bin/g++-15 "${pkgdir}/opt/cuda/bin/g++"

  # Install profile and ld.so.config files
  install -Dm755 "${srcdir}/cuda.sh" "${pkgdir}/etc/profile.d/cuda.sh"
  install -Dm644 "${srcdir}/cuda.conf" "${pkgdir}/etc/ld.so.conf.d/cuda.conf"

  # Install pkgconfig files (explicit mode: sources may be 0640 due to umask)
  install -dm755 "${pkgdir}/usr/lib/pkgconfig"
  install -m644 "${srcdir}"/*.pc "${pkgdir}/usr/lib/pkgconfig/"

  mkdir -p "${pkgdir}/usr/share/licenses/${pkgname}"
  ln -s /opt/cuda/doc/pdf/EULA.pdf "${pkgdir}/usr/share/licenses/${pkgname}/EULA.pdf"

  # Fix Makefile paths to CUDA
  for f in $(find "$pkgdir"/opt/cuda -name Makefile); do
    sed -i "s|/usr/local/cuda|/opt/cuda|g" "$f"
  done

  # Create /usr/local/cuda via systemd-tmpfiles instead of shipping it in the package:
  # /usr/local is reserved for local admin use, and 'L' never overwrites an existing
  # path, so pre-existing links or directories cause no file conflict.
  install -dm755 "${pkgdir}/usr/lib/tmpfiles.d"
  printf '%s\n' 'L /usr/local/cuda - - - - /opt/cuda' \
    > "${pkgdir}/usr/lib/tmpfiles.d/${pkgname}.conf"
}

# vim:set ts=2 sw=2 et:
