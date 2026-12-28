# Maintainer: Twilight0 <twilight0@vivaldi.net>

pkgname=vulkan-nouveau-aliveos
epoch=1
pkgver=26.3.2
pkgrel=5
pkgdesc="Open-source Vulkan driver for NVIDIA GPUs (AliveOS NVK / Fermi research fork)"
url="https://github.com/Twilight0/vulkan-nouveau-aliveos"
arch=('x86_64')
license=('MIT AND BSD-3-Clause AND SGI-B-2.0')
depends=(
  'expat'
  'glibc'
  'libdisplay-info'
  'libdrm'
  'libelf'
  'libgcc'
  'libstdc++'
  'libx11'
  'libxcb'
  'libxshmfence'
  'spirv-tools'
  'systemd-libs'
  'vulkan-icd-loader'
  'vulkan-mesa-implicit-layers'
  'wayland'
  'xcb-util-keysyms'
  'zlib'
  'zstd'
)
makedepends=(
  'bison'
  'cbindgen'
  'clang'
  'cmake'
  'elfutils'
  'flex'
  'glslang'
  'libxrandr'
  'llvm'
  'meson'
  'python-mako'
  'python-packaging'
  'python-yaml'
  'rust'
  'rust-bindgen'
  'spirv-llvm-translator'
  'wayland-protocols'
  'xorgproto'
)
optdepends=('vulkan-mesa-layers: additional vulkan layers')
provides=(
  "vulkan-nouveau=1:${pkgver}-${pkgrel}"
  'vulkan-driver'
)
conflicts=('vulkan-nouveau')
options=(
  !lto
  !debug
)
source=(
  "https://archive.mesa3d.org/mesa-${pkgver}.tar.xz"
  "0001-nouveau-nvk-nak-initial-Fermi-NVC3-SM20-bring-up.patch"
  "0002-nouveau-nvk-nak-Fermi-bound-textures-and-NV9039-M2MF.patch"
  "0003-nouveau-nvk-nak-Fermi-compute-dynamic-tex-txs-and-SU.patch"
  "0004-nouveau-nvk-Fermi-NV9039-M2MF-fill-update-and-subcha.patch"
  "0005-nouveau-nak-SM20-place-oDepth-immediately-after-colo.patch"
  "0006-nouveau-nvk-nak-Fermi-compute-3D-CB0-indirect-dispat.patch"
  "0007-nouveau-nvk-nak-Fermi-conformance-fixes-storage-image.patch"
  "0008-nouveau-nvk-nak-Fermi-3D-storage-image-z-tiling.patch"
  "0009-nouveau-nvk-enable-Fermi-by-default-without-opt-in-e.patch"
  "0010-nouveau-nak-SM20-lower-al2p-to-iadd-on-Fermi.patch"
  "0011-nouveau-nvk-conditional-fermi-drains-and-descriptor-cache.patch"
  "0012-nouveau-nvk-fermi-tex-pool-and-flush.patch"
  "0013-nouveau-nvk-enable-maxwell-compression.patch"
  "0014-nouveau-nvk-skip-redundant-sync-exec.patch"
  "0015-nouveau-nvk-page-align-compression.patch"
  "0016-nouveau-nvk-wayland-feedback-queue.patch"
  "0017-nouveau-nvk-wayland-cross-gpu-explicit-sync.patch"
  "0018-nouveau-nvk-zcull-comp-page.patch"
  "0019-nouveau-nak-promote-literals-to-constant-bank.patch"
  "0020-nouveau-nvk-nak-vectorize-bounded-ubo-loads.patch"
  "0021-nouveau-nvk-page-align-image-va.patch"
  "0022-nouveau-nvk-cbuf-promote-vertex-ubo.patch"
  "0023-nouveau-nvk-zcull-conservative-depth-hints.patch"
  "0024-nouveau-nvk-zcull-transfer-invalidate.patch"
  "0025-nouveau-nvk-zcull-max-region-width.patch"
  "0026-nouveau-nvk-dedupe-fermi-compute-cb-bindings.patch"
  "0027-nouveau-nvk-fermi-tex-cache-flush-invalidate.patch"
  "0028-nouveau-nvk-enable-vulkan-1.4-maxwell-host-image-copy.patch"
  "0029-nouveau-nvk-draw-indirect-count-pre-turing.patch"
  "0030-nouveau-nak-fp64-atomics-maxwell.patch"
  "0031-nouveau-nak-compute-deriv-mode.patch"
  "0032-nouveau-nvk-compute-derivatives-maxwell.patch"
  "0033-nouveau-nvk-fermi-sync-cb-selector.patch"
  "0034-nouveau-nak-elide-uniform-if-sync-and-thread-jumps.patch"
  "0035-nouveau-nak-post-ra-mov-prop.patch"
  "0036-nouveau-nak-constant-copy-cse.patch"
  "0037-nouveau-nak-gate-new-passes-by-sm.patch"
  "0038-nouveau-nvk-conservative-raster-gs-emulation.patch"
  "0039-nouveau-nvk-cooperative-matrix-replication.patch"
  "0040-nouveau-nvk-cache-sync-error-check.patch"
  "0041-nouveau-nvk-gate-literal-cbuf-reservation.patch"
  "0042-nouveau-nvk-gate-fermi-compute-invalidation.patch"
  "0043-nouveau-nvk-nak-fermi-tex-limits-and-tsc-slot.patch"
  "0044-nouveau-nvk-fermi-unnormalized-coords.patch"
  "0045-nouveau-nvk-fermi-restore-cb0-execute-commands.patch"
  "0046-nouveau-nvk-fermi-mark-cb0-dirty-dispatch-indirect.patch"
  "0047-nouveau-nvk-fermi-dedupe-compute-root-desc.patch"
  "0048-nouveau-nvk-gate-storage-image-multisample-kepler.patch"
  "0049-nouveau-nak-loop-sm20-shuffle-ballot.patch"
  "0050-nouveau-nvk-fermi-tex-cache-flush-invalidate.patch"
  "0051-nouveau-nak-prepass-reject-cycle-worse-orders.patch"
  "0052-nouveau-nak-phi-web-home-persistence.patch"
  "0053-nouveau-nak-cycles-stats-logging.patch"
  "0054-nouveau-nak-sm20-bar-dst-rz.patch"
)

# Rust crates required by Mesa NVK / NAK subprojects (Mesa 26.3.2)
declare -A _crates=(
  bitflags         2.9.1
  cfg-if           1.0.0
  equivalent       1.0.1
  errno            0.3.12
  hashbrown        0.14.1
  indexmap         2.2.6
  libc             0.2.185
  log              0.4.27
  mach2            0.7.0
  once_cell        1.8.0
  paste            1.0.14
  pest             2.8.0
  pest_derive      2.8.0
  pest_generator   2.8.0
  pest_meta        2.8.0
  proc-macro2      1.0.86
  quote            1.0.35
  remain           0.2.12
  roxmltree        0.20.0
  rustc-hash       2.1.1
  rustix           1.1.4
  syn              2.0.87
  thiserror        2.0.11
  thiserror-impl   2.0.11
  ucd-trie         0.1.6
  unicode-ident    1.0.12
  windows-link     0.2.0
  windows-sys      0.61.1
  xml              1.2.1
  zerocopy         0.8.13
  zerocopy-derive  0.8.13
)

for _crate in "${!_crates[@]}"; do
  _ver="${_crates[$_crate]}"
  source+=(
    "${_crate}-${_ver}.tar.gz::https://static.crates.io/crates/${_crate}/${_ver}/download"
  )
done

sha256sums=('a517285df253e605b5f5cb3ed600c2b2d44540e32ce46aa118d244bec89b103d'
            '0f0f3d9b6c10842a4a2470a6dbee5ffe836d821066f760f4b39b7a400f8a7007'
            'f88413bdfd41c2cb53ffca4da5bbac307144e1f2adfe40b4322719c9fa64ab1b'
            'c7784c532b5484cc134ed0ade6d92bc21fdd650379eac7eaad16beb779c995ae'
            '08533d2694e703c0585cc6d24ea34b6900db1de0239055ccc9cec8178fbc0193'
            'cf39621039dc0552bb8e547869dc7b5209de9df4d0c219485433a24d68eac1e6'
            '5585bb8ff859b9173f989c7ac92b0ff2e0e0c89bbca7296b1394de792cbb17e6'
            '278852c8054f02fe6ebda9d551848615d91ed70dd4b7e2660f6ad750225994d5'
            'aefe104bd06b0bdf7301440c1d2159befb52ba26bf936aca3ba1c070fa09aac7'
            '68cf89d04a47597cdc95e450f506748cc662b4337693f3759fc48501d966933c'
            '4b3a23871376ccf51834eebe86af9e8b787f00b2305bf1483c64d65fa76a193d'
            '65f68bcd8acf8ace53491ccb57c85d92a5462f41435028419442bc8dd15ef087'
            '09b4cdd1a899efadc34a5598ae29d09e321c54dd82282589ec653810153665c5'
            'f98f82dc6e84ac283e44fd90a177ffed925f25f85eb4b286ff39ca4bac9034b1'
            '92d9c5da1f8f43c6758e2619f2c69f3d8a5950e0927111d2b640d7a1bfc0518e'
            '25ba3de2ee40227a59b40ce0e462a3c31e0574fb74b6234bcd09d4183153722c'
            '8d74f0d7d5a404e0d648c4ca43a1aae974c8d8f51a3be06c25eced28d8c97583'
            'a23e2fd464beeb8f0173d2116a50f45648ef8639c5548a45271110c9000e3e66'
            '10a5a6a74480f612be1aa1e07363f2d756a0b2ee65944cfa40f55bc082b6618e'
            '395b7ce9ebd4eb069ee2a96f6dc515d596eef5d9eb1b2a9047b5de53002e603d'
            '4505583cd1965c53c07a0f10ba4155f009dc1ace3db5f52edc896525ef905139'
            '375c05e4e1532f43ffef41fb94f2fa989de40793e37909fca92291b4ba4ac118'
            'f80f2f3bb9eced267694b1a4bb5ba7d7ca3913aa8fac1fe99a7aa8c4e458e597'
            '35cd1b3301a69185384104f2421c093deae7b60838ace2c0ba32a1d774a53e34'
            'b5000563b847e567fbbbac36cb5338708fb90f2897484542687cc4270a63795b'
            '7f41a92a11bd66e34ee2d451acd14978af40b80b9765997ae54a145d78a25747'
            '9a5094b663bc31b35fcf07faf0e50408fccd67917e6a127f55594b5e9b44453c'
            '5b0f59fcba1a262c81736f5228562d1dbfde8b4b68cf5d938d91400aca4536dc'
            '8832314b040f0627d768454dd81ded998ec70ef7e00195583cc08b02aba4d4c1'
            '963997c1af0c5cbcc7051a54563a982c537ae2f52d952320502d412adc136d09'
            '4a80a9fd432ff9a3ae68d018e48dfc228474b0338c23d62af9204426d07b4641'
            'c7b3dd488e97ab6b31589c7832c6e4f0dc5b056098033b5c88bd670adee7f876'
            'ff864d1d45c82ac2d3c170c30cdd7cba20f4cbb3b0c108a4ed8947266f439f28'
            '22b8eaf9a4f02521b13ff05ea2177199921baa2d32ecbff00fe1930ded1d31b3'
            '3e0f2c281d1dfa84f386eb438685c295999861e25640879dacb691a8d39141c5'
            '5dbf1de51ba3afe323430baadb216b69afbe5ffa6df4f302c44422e7e0f3b3df'
            '7027bdcef22dae87d3ef56f2018509ffac97dd9068ecc447afc5ddc9d4ddc13e'
            '7afa544a1dadde33edc41b96ccb245e1a7586a473af0c56e0a062a7700e06e18'
            '41a8973be2d903594fd249b1987363f6b065ed18890054fcd37b185976f264d1'
            '6fc9d71fe812e5fe14303c830acba00dde338609bc42bcdc5f9cfd780d89d30a'
            '221d3fee5c8d59df53c29797e428943168dd4b91e1d6c0f746263837721d2bb8'
            'cdf1b70e107fdd73eb94f2814975fafc677dc5f334811eff96eeebbf0211ce5b'
            'b07e2579b3f08c345cc781836e3f7e5d4e6fab60871d9f1cae37ddf7dee34959'
            '1006b562e444dc682a5334f4d094cb23950be5b585c2f71d88d07751b449bce5'
            'b05ea385afee4d9692b77d6b33834659742ac7e45cd3df827c0b2e73e7fd6a5d'
            '1c97433bdb0fa7ea72041712dde744a89ccb4a5aa439370b4843c5ad4d03db00'
            '13c71872eb5f7ebd3a95a994ebfdcb57f9165e26cb3756e3f49e18075598609d'
            '64ed9eb2d250eb7375013fcd0e2aa61473fc795ea2440f4e5cbfbe0c6dc80c82'
            'bc00dbfaf71482be6a3e59aaa027f1a289ee1739b0da424fd8514c81850e8208'
            '46ee8affe9eaabeddc7f4b65d0197004814eb314260d74bd9f22783ca68dadba'
            '57ca5ff82fd5f9c95fd8e8161003c18b12905b9d715cdc158601bad808738ace'
            '32db9056fd13bc51d1d6a408faa7151d5dd26f5780b1785482861e08ec026024'
            'a817d7a91bf4feee4a3251fc0b91bc661cda04e5b26db52e7815af168440296d'
            '5d0aeda69dac52caa0f62360f7183db40d2a0339f42c256c6d62156b1743df99'
            'd4a16aacf1d2ba9fd799d1503433343fd854aeb2ab6b2be4f41d649cf579d9bf'
            'b8aa498d22c9bbaf482329839bc5620c46be275a19a812e9a22a2b07529a642a'
            '67914ab451f3bfd2e69e5e9d2ef3858484e7074d63f204fd166ec391b54de21d'
            'ed646292ffc8188ef8ea4d1e0e0150fb15a5c2e12ad9b8fc191ae7a8a7f3c4b9'
            '7f9f832470494906d1fca5329f8ab5791cc60beb230c74815dff541cbd2b5ca0'
            '52ff2c0fe9bc6cb6b14a0592c2ff4fa9ceb83eea9db979b0487cd054946a2b8f'
            '168fb715dda47215e360912c096649d23d58bf392ac62f73919e831745e40f26'
            '7dfda62a12f55daeae5015f81b0baea145391cb4520f86c248fc615d72640d12'
            '13dc2df351e3202783a1fe0d44375f7295ffb4049267b0f3018346dc122a1d94'
            '7988d73a4303ca289df03316bc490e934accf371af6bc745393cf3c2c5c4f25d'
            '45e46c0661abb7180e7b9c281db115305d49ca1709ab8242adf09666d2173c65'
            '357703d41365b4b27c590e3ed91eabb1b663f07c4c084095e60cbed4362dff0d'
            'baf1de4339761588bc0619e3cbc0120ee582ebb74b53b4efbf79117bd2da40fd'
            '1ad5e011230cad274d0532460c5ab69828ea47ae75681b42a841663efffaf794'
            '5e719e8df665df0d1c8fbfd238015744736151d4445ec0836b8e628aae103b77'
            'd725d9cfd79e87dccc9341a2ef39d1b6f6353d68c4b33c177febbe1a402c97c5'
            '26afc1baea8a989337eeb52b6e72a039780ce45c3edfcc9c5b9d112feeb173c2'
            '3354b9ac3fae1ff6755cb6db53683adb661634f67557942dea4facebec0fee4b'
            '1b8e56985ec62d17e9c1001dc89c88ecd7dc08e47eba5ec7c29c7b5eeecde967'
            '6f109e41dd4a3c848907eb83d5a42ea98b3769495597450cf6d153507b166f0f'
            '291ec9ab5efd934aaf503a6466c5d5251535d108ee747472c3977cc5acc868ef'
            '6c20b6793b5c2fa6553b250154b78d6d0db37e72700ae35fad9387a46f487c97'
            'b0d28e293f2b8c9d2b2d1c0193bd3c1cbdc0d2cf396888dc01162f7cf9d6c3f3'
            'de3145af08024dea9fa9914f381a17b8fc6034dfb00f3a84013f7ff43f29ed4c'
            'cea14ef9355e3beab063703aa9dab15afd25f0667c341310c1e5274bb1d0da18'
            'b6fe4565b9518b83ef4f91bb47ce29620ca828bd32cb7e408f0062e9930ba190'
            '198db74531d58c70a361c42201efde7e2591e976d518caf7662a47dc5720e7b6'
            'd452f284b73e6d76dd36758a0c8684b1d5be31f92b89d07fd5822175732206fc'
            '5443807d6dff69373d433ab9ef5378ad8df50ca6298caf15de6e52e24aaf54d5'
            'db7d01726be8ab66ab32f9df467ae8b1148906685bbe75c82d1e65d7f5b3f841'
            '692fcb63b64b1758029e0a96ee63e049ce8c5948587f2f7208df04625e5f6b56'
            '25aa4ce346d03a6dcd68dd8b4010bcb74e54e62c90c573f394c46eae99aba32d')

prepare() {
  cd "mesa-${pkgver}"

  local src
  for src in "${source[@]}"; do
    src="${src%%::*}"
    src="${src##*/}"
    [[ $src = *.patch ]] || continue
    echo "Applying patch $src..."
    patch -Np1 < "../$src"
  done

  echo "${pkgver}-aliveos.${pkgrel}" > VERSION
}

build() {
  local meson_options=(
    --optimization 2
    -D android-libbacktrace=disabled
    -D b_ndebug=true
    -D egl=disabled
    -D expat=enabled
    -D gallium-drivers=
    -D gallium-mediafoundation=disabled
    -D gallium-rusticl=false
    -D gallium-va=disabled
    -D gbm=disabled
    -D gles1=disabled
    -D gles2=disabled
    -D glvnd=disabled
    -D glx=disabled
    -D html-docs=disabled
    -D intel-rt=disabled
    -D libunwind=disabled
    -D llvm=enabled
    -D microsoft-clc=disabled
    -D platforms=x11,wayland
    -D shared-llvm=enabled
    -D spirv-tools=enabled
    -D teflon=false
    -D valgrind=disabled
    -D vulkan-drivers=nouveau
    -D vulkan-layers=
    -D vulkan-manifest-per-architecture=false
    -D xmlconfig=enabled
    -D zlib=enabled
    -D zstd=enabled
  )

  export MESON_PACKAGE_CACHE_DIR="$srcdir"

  arch-meson "mesa-${pkgver}" build --auto-features=auto "${meson_options[@]}"
  meson compile -C build
}

package() {
  local staging="$srcdir/stage"
  rm -rf "$staging"
  meson install -C build --destdir "$staging" --no-rebuild

  install -Dm755 "$staging/usr/lib/libvulkan_nouveau.so" -t "$pkgdir/usr/lib"
  install -Dm644 "$staging/usr/share/vulkan/icd.d/nouveau_icd.json" -t "$pkgdir/usr/share/vulkan/icd.d"
  install -Dm644 "mesa-${pkgver}/docs/license.rst" -t "$pkgdir/usr/share/licenses/${pkgname}"
}
