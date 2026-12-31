# Maintainer: agony <27015 at riseup dot net>

pkgname=magnitude-bin
pkgver=0.3.60
pkgrel=1
pkgdesc='Inference engine that spreads models across your GPU, RAM, and SSD (prebuilt)'
arch=('x86_64' 'aarch64')
url='https://github.com/magnitudedev/magnitude'
license=('Apache-2.0 AND LicenseRef-NVIDIA-CUDA')
depends=('glibc' 'libgcc' 'libstdc++' 'bash')
optdepends=('vulkan-icd-loader: inference on Vulkan GPUs'
            'nvidia-utils: inference on NVIDIA GPUs')
provides=("magnitude=${pkgver}")
conflicts=('magnitude' 'magnitude-desktop')
options=('!strip' '!debug')
install=magnitude-bin.install
_release="${url}/releases/download/%40magnitudedev%2Fcli%40${pkgver}"
source=('magnitude.sh')
source_x86_64=("magnitude-cli-only-${pkgver}-x86_64.tar.gz::${_release}/magnitude-cli-only-linux-x64-gnu.tar.gz"
               "magnitude-icn-base-${pkgver}-x86_64.tar.gz::${_release}/magnitude-icn-base-linux-x64-gnu.tar.gz")
source_aarch64=("magnitude-cli-only-${pkgver}-aarch64.tar.gz::${_release}/magnitude-cli-only-linux-arm64-gnu.tar.gz"
                "magnitude-icn-base-${pkgver}-aarch64.tar.gz::${_release}/magnitude-icn-base-linux-arm64-gnu.tar.gz")
sha256sums=('2852139dc3aa194c522a66d7ed93fe1687159cdc58706c6d2a79d6c93160feff')
sha256sums_x86_64=('d48f2b5ec0f845840119459fb1e211f9688fa9da79678344cf9c591144938f9a'
                   '5dc61f828b3b615499c6b71b140b0013ad977f2c314e1c00d0cbb59b4deff138')
sha256sums_aarch64=('1914f16bc1c3b56f7299ea1703673613b8b463a0b43bbd5082e57c2ee2b48b07'
                    '28db054d35fc45f59bf3f70f5b608e9f4eb7a6cb3265e5c0f595b5b20f473e7b')

build() {
  local _build
  _build="$(bin/magnitude-inference version --json | sed -n 's/.*"native_build":"\([^"]*\)".*/\1/p')"
  printf '{"schemaVersion":1,"nativeBuild":"%s"}\n' "${_build}" > installation.json
  for shell in bash fish zsh; do
    HOME="${srcdir}" ./magnitude completion "${shell}" > "completion.${shell}"
  done
}

package() {
  local _cli="${pkgdir}/usr/lib/magnitude/cli"
  local _engine="${pkgdir}/usr/lib/magnitude/inference"
  install -Dm755 magnitude magnitude-service magnitude-command desktop-host.node -t "${_cli}/${pkgver}"
  install -Dm644 update-configuration.json update-trust.json -t "${_cli}/${pkgver}"
  ln -s "${pkgver}" "${_cli}/current"
  install -Dm755 bin/magnitude-inference -t "${_engine}/bin"
  install -Dm644 catalog/model-planner-inputs.bundle -t "${_engine}/catalog"
  install -Dm755 runtime/libnvrtc.so.12 runtime/libnvrtc-builtins.so.* -t "${_engine}/runtime"
  install -Dm644 runtime/NVRTC-LICENSE.txt -t "${_engine}/runtime"
  install -Dm644 installation.json -t "${_engine}"
  install -Dm755 magnitude.sh "${pkgdir}/usr/bin/magnitude"
  install -Dm644 completion.bash "${pkgdir}/usr/share/bash-completion/completions/magnitude"
  install -Dm644 completion.fish "${pkgdir}/usr/share/fish/vendor_completions.d/magnitude.fish"
  install -Dm644 completion.zsh "${pkgdir}/usr/share/zsh/site-functions/_magnitude"
  install -d "${pkgdir}/usr/share/licenses/${pkgname}"
  ln -s /usr/lib/magnitude/inference/runtime/NVRTC-LICENSE.txt "${pkgdir}/usr/share/licenses/${pkgname}/NVRTC-LICENSE.txt"
}
