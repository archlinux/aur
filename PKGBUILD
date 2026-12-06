# Maintainer: Anton Karmanov <a.karmanov@inventati.org>

_upstream_name='Stompbox'
pkgname="stompbox-jack"
pkgver='0.3.0'
pkgrel=1
pkgdesc='Guitar amplification and effects library (headless JACK client)'
arch=('x86_64' 'aarch64')
url="https://github.com/mikeoliphant/${_upstream_name}"
license=('GPL-3.0-only' 'BSD-3-Clause' 'MIT' 'Unlicense' 'Zlib')
groups=('pro-audio')
depends=('glibc' 'jack' 'libgcc' 'libstdc++')
makedepends=('cmake' 'git' 'libjack.so')
_dr_libs_ref='a4b73d3d423e1cea0652b76d0806e7620337a40f'
_r8brain_free_ref='3c930bf6825c0cfea4a813210c83b1a650c820b5'
_wdl_ref='35d382f78b0c23f7d8bdff48e5069882d644c14c'
_neural_audio_ref='73fc5452958fdd17c9bc5f7a07d9167820bd54ae'
_neural_amp_modeler_core_ref='896c5f17f0fd00c0af056e18a4fe66f19cfbeb52'
_rt_neural_ref='5909c44909cd6100367f62cd04b348de85d57dbf'
_math_approx_ref='f6d55e70f0c5e888d3a0c4e252b02b530210c78a'
source=(
  "stompbox-v${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz"
  "https://github.com/mackron/dr_libs/archive/${_dr_libs_ref}.tar.gz"
  "https://github.com/avaneev/r8brain-free-src/archive/${_r8brain_free_ref}.tar.gz"
  "https://github.com/mikeoliphant/WDL/archive/${_wdl_ref}.tar.gz"
  "https://github.com/mikeoliphant/NeuralAudio/archive/${_neural_audio_ref}.tar.gz"
  "https://github.com/mikeoliphant/NeuralAmpModelerCore/archive/${_neural_amp_modeler_core_ref}.tar.gz"
  "https://github.com/mikeoliphant/RTNeural/archive/${_rt_neural_ref}.tar.gz"
  "https://github.com/Chowdhury-DSP/math_approx/archive/${_math_approx_ref}.tar.gz"
)
b2sums=(
  '02d97a3525d603d1ef8c3e4ca127aea87f85cd17e6d7f209244201a1e996715f96115109d764461eb4493d2e87280743e988035b53842a98b16045b1a964f253'
  '5a15a755f8e40fc473000d48d9cf3715121404a4725a5753aae33734739567e77abcb2d1bd94f9869e803854241385059ff635bdf8249264b604cc72f1d5c10e'
  'fc6fe2dd4e7cea9b9d51e7bc3c404d2877a50a96d94a63e40258dffe1327a939fd4e101697dc0f4b4c2f37dd4e1839de793c789ffce7099f7f0ffea5af100fda'
  'd82d52e24822282138bf6e7e2707a1ae14632f6a7dd40a1bda760e4bab44ffdba1532d7b0a8bd635f08f1d2b5d187b9066dfde18f2bc193bf1d6902279077ed3'
  'b5dc8f5f488ed1a0733aa724660cb1c14ad3f38d34402015032423cf18cff0a7c42c7072b86c5127a7aa7804868af195b6e3bc482a7cd3daece05d8c3792755b'
  'c1edaa54615e8f6cd6ea5c5450623d59c202b5d3aa45f7a12bf33c11f735fda52857b019d0f3e2f0b60aded323aeef776131228886a03d55b9e53ff7989004e4'
  '8fa7bf70e4a315f8c64df99cdb95201404c98c46af6a422ce09af0831356320d80f7537a5a17df7628658c0bd5db5450df90155256237e182e959f069ae2a1b7'
  'c0793af233dbdefde7d8397428b01f4edbb59cca791433f60acdb1eec91a31fc78e523571b0e84041ec08d843cd8ed8843f3c53d1bead462420f02c8027508ad'
)
_main_src_dir="$_upstream_name-${pkgver}"

prepare() {
  submodules=(dr_libs r8brain-free-src WDL NeuralAudio)
  submodules_refs=("$_dr_libs_ref" "$_r8brain_free_ref" "$_wdl_ref" "$_neural_audio_ref")
  len=${#submodules[@]}
  for (( i=0; i<$len; i++ )); do
    submod_dir="${_main_src_dir}/Dependencies/${submodules[$i]}"
    rmdir "$submod_dir"
    ln -s -r "${submodules[$i]}-${submodules_refs[$i]}" "$submod_dir"
  done

  submodules=(NeuralAmpModelerCore RTNeural math_approx)
  submodules_refs=("$_neural_amp_modeler_core_ref" "$_rt_neural_ref" "$_math_approx_ref")
  len=${#submodules[@]}
  for (( i=0; i<$len; i++ )); do
    submod_dir="${_main_src_dir}/Dependencies/NeuralAudio/deps/${submodules[$i]}"
    rmdir "$submod_dir"
    ln -s -r "${submodules[$i]}-${submodules_refs[$i]}" "$submod_dir"
  done
}

build() {
  cd "${_main_src_dir}/build/"
  cmake .. -DCMAKE_BUILD_TYPE='Release' 
  cmake --build stompbox-jack/
}

package() {
  cd "${srcdir}/${_main_src_dir}/build/"
  install -D -m 755 stompbox-jack/stompbox-jack -t "${pkgdir}/usr/bin/"

  cd "${srcdir}/${_main_src_dir}/"
  install -D -m 644 CREDITS.md README.md -t "${pkgdir}/usr/share/docs/${_upstream_name}/"

  install_license() {
    local dep=$1
    local lic_dir="${pkgdir}/usr/share/licenses/${pkgname}/"
    install -D -m 644 "${dep}/LICENSE" "${lic_dir}/LICENSE_${dep}"
  }

  cd "${srcdir}/${_main_src_dir}/Dependencies/"
  install_license NeuralAudio
  install_license r8brain-free-src
  install_license dr_libs

  cd "${srcdir}/${_main_src_dir}/Dependencies/NeuralAudio/deps/"
  install_license NeuralAmpModelerCore
  install_license RTNeural
  install_license math_approx
}
