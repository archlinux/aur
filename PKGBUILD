# Maintainer: agony <27015 at riseup dot net>

pkgname=magnitude-bin
pkgver=0.3.56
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
sha256sums_x86_64=('334f1cb6f2d55175f9f5dc9df46e1da9f29101e7493b30b373ba3e4dabbabcee'
                   '9fe1bb5e831acb7f92c8f08612c5c0ca2f54f659429cff1b107e42a24ccadec7')
sha256sums_aarch64=('6cfa37273a51db0b3a319f23641a2de8930405379096404a7710d0a7cde83a10'
                    '53ad093bb3dce695c19e350bf1acc26cdede8a8213ca230bcc2b17495f0c7ec1')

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
