# Maintainer: agony <27015 at riseup dot net>

pkgname=magnitude-bin
pkgver=0.3.53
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
sha256sums_x86_64=('fc4c4e0fe266ee73e5cfa66df741b77c4abad39f1a9b8f4d534d4a623bf6583f'
                   'f1363bc06926d9b5ba156a4cc9e7f80397c93041ba0ecf830f3444aa51b4e7a5')
sha256sums_aarch64=('23f78b6ca9afb57c85ebd85c19dfdd6312786bd1b233d19ef11031131530cfd5'
                    '6d2f6de718345978af04b4124537770dac26d67660c41945af6e2423c1bb142a')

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
