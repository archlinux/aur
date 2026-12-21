pkgname=viseron
pkgver=3.7.0
pkgrel=5
pkgdesc="Self-hosted, local only NVR with object detection"
arch=('x86_64')
url="https://github.com/roflcoopter/viseron"
license=('MIT')
depends=(
    'ffmpeg'
    'postgresql-libs'
    'python'
    'python-gobject'
    'python-numpy'
    'python-pillow'
    'python-psycopg'
    'python-pytorch'
    'python-requests'
    'python-scikit-learn'
    'python-torchvision'
    'python-yaml'
)
optdepends=(
    'libedgetpu: for USB Coral support'
    'cuda: for GPU support'
)
makedepends=(
    'cmake'
    'gcc'
    'gobject-introspection'
    'nodejs'
    'npm'
    'pkgconf'
    'python-pip'
    'python-wheel'
)
source=(
    "$pkgname-$pkgver.tar.gz::https://github.com/roflcoopter/viseron/archive/refs/tags/v${pkgver}.tar.gz"
    "https://raw.githubusercontent.com/AlexxIT/go2rtc/v1.9.9/www/video-rtc.js"
    "viseron.service"
    "viseron-go2rtc.service"
    "viseron.sysusers"
    "viseron.tmpfiles"
    "viseron-nginx.conf"
    '01-setup.patch'
    '02-arch-fixes.patch'
    '03-arch-ffmpeg-path.patch'
    '04-go2rtc-config-path.patch'
    '05-arch-python3.14-fork.patch'
    '06-fhs-storage-defaults.patch'
    '07-ffmpeg8-fps-mode.patch'
    '08-optional-sdk-imports.patch'
    '09-share-yolo-detector.patch'
    '10-psycopg3-utcdatetime-interval.patch'
    '11-psycopg3-thumbnail-id-int.patch'

)
b2sums=('fa3e0be224975934ab06ff81c0559d1450695f196bb06737d01d33c9ecef26055818ee44f5c4e4d96a348de93248ee1bb49ceafb9583e3350b648986047fafdc'
        '45897a2392b7b84a630999ba6c9680754c0902cdd0907ef3a26a3a36f761ed479dc1fa6d21262d93081c92bbe1852efadde85542f67c31f5a63e2a75da628208'
        '9086ff90da035bfaea95b9f60012e929f1d8b4a8524225dc030245c931cafed0e798906209636b3699a4707a1927a6efe6aa02be9324761ca7f9b83144fa3bd9'
        'bf5c9abe11e112157d67e267fc906702ee13ce6937cf31a3a434acc55f45f0fcb09488a21391d8f8e15968da59b3e5b3caa9dc1b94a9371cedf5fd1ab08fc629'
        '9f7963c50af8ced548f868a3a2d6bfe7819feb9870244ef5efd8b22bdbe9465b4eece7f2208482b272bb3c8f91c1fe48fe9c85f4e1f3b213be93edfd9a0eea8e'
        'aa302328feabcb15a39b1a0518b42c267d69c18c0cfe8e587bad49b5ae45e9f10c182cc88d0fcf0d4842f499220309b3d43fd7cb518252963fccf64b8c73d18e'
        'b72c6d2d574d91fdcbf1411cf406367a56fbf8aba8ce29a2623b77269b6d0f2760ed4cc6dca05856d3737a80410c0b7b480f1b8fcbb2c2235fc9f5cd657452a1'
        'e1c6fc896c8eeaffe2b57c856195ddddaaa938da01d234f13de64cba4bfef9ae857236b9f6c050a591dd963089aedc553ed32f38185853ac82907ff766b37087'
        '0dde6b537f74d01a5c02e884bc924aa1c01a2218cf34214e2e1f064bd6f2fb8eb6ec20665c45e6e105d80ff6188771bd4cc63486414ecf9c7350471a1a859833'
        '09a17b9f798e76c4b7b4843e3095461bb540a600366450a377bb1e58b96b8f512f00742754e4dbfd1186fad9e99b69e25b2ef0d1b8751d632c13948a0e4103f1'
        'f052676d02382fa35cddd463cb43d985c9d7cd4d8c0ac1043eb157e4a4984db7e27d451e9123f879997608ca3607aa72fd785dad1ff88188f9c6ffdb10709cac'
        '0f3dc0335fc58d46ec957e91064a1d7e506c9abaa861387aac14dbf6a98cda1a1f89b0d89a2f038a47f7b91fc223cc91dda1218c8fa78e2104a93147effc2da4'
        'a8792a48ac1324da491e72e20475a36759473fa903f5908f0269b66a0c1bf33694eb9a54e9d2a78d2658f94cd311c5b32eafb855ad3e6418bb7dbe9fe091701b'
        '13ff5fc4c6f1c67532569438e43f4ae8a8cdeb892e9f6a2f7f629ed8a7aa016615fab063ac86e04a22ae1372a6b2153d897e11698edc33a8eb52dd30d1e13644'
        '29646f2b86a0189b00b3fec79df6b09aec6b968f7333bdeadac06144010fdd8c754c710d201e07b52b688a74ee22075ec7661ec702f1f2865226a1db35ada2a1'
        'b61fd5b4cba2a4a8b63424cb62d347007429cbf6ba7c2155a6a13ff8442d2379d012716efceab7c80377aeb4f0d6a2af05b002e62a5c7cc9541455315485b08e'
        '2586b522250bc141be2e33ef614b032fe5693e1390f90e4ee29cf52cec35e77c287676bd685fe82b7fc3835481bcc42faf8ad2937f1361180ab1cce9479a0c08'
        'e82e51946c5e31f85cd4e491c6945bb0fc11fef2322df4c20e855cd1c158de4354d4030b1f3366caa8634ef9898e42787222404035ff5a832c7f55a08ab2ca72')

prepare() {
  cd "$pkgname-$pkgver"

  local p
  for p in "$srcdir"/*.patch; do
    if [ -f "$p" ]; then
      msg2 "Applying patch: $(basename "$p")"
      patch -Np1 -i "$p"
    fi
  done

  sed -i 's/==/>=/' requirements.txt
  sed -i '/^\(dlib\|psycopg2-binary\|deepstack-python\)\([<=>[:space:]]\|$\)/d' requirements.txt
}

build() {
  export NODE_OPTIONS=--max-old-space-size=4096

  cd "$pkgname-$pkgver"

  pushd frontend > /dev/null
  npm ci
  cp "${srcdir}/video-rtc.js" src/components/player/liveplayer/

  npm run build
  popd

  mkdir -p viseron/frontend
  cp -r frontend/dist/* viseron/frontend/
}

package() {
  depends+=(
    'cpulimit'
    'go2rtc'
    'python-dlib'
  )

  cd "$pkgname-$pkgver"

  install -Dm644 "$srcdir/viseron.service" "$pkgdir/usr/lib/systemd/system/viseron.service"
  install -Dm644 "$srcdir/viseron-go2rtc.service" "$pkgdir/usr/lib/systemd/system/viseron-go2rtc.service"
  install -Dm644 "$srcdir/viseron.sysusers" "$pkgdir/usr/lib/sysusers.d/viseron.conf"
  install -Dm644 "$srcdir/viseron.tmpfiles" "$pkgdir/usr/lib/tmpfiles.d/viseron.conf"
  install -Dm644 "$srcdir/viseron-nginx.conf" "$pkgdir/usr/share/doc/$pkgname/nginx.conf.example"

  install -d "$pkgdir/usr/lib/viseron"
  python -m venv --system-site-packages "$pkgdir/usr/lib/viseron"
  source "$pkgdir/usr/lib/viseron/bin/activate"

  pip install --upgrade pip
  pip install -r requirements.txt

  # Viseron expects to run from its source tree.
  cp -r manager.py viseron "$pkgdir/usr/lib/viseron/"

  pip cache purge
  find "$pkgdir/usr/lib/viseron" -maxdepth 2 -type f -exec grep -IlZ "$pkgdir" {} + | xargs -0r sed -i "s|$pkgdir||g"
  find "$pkgdir/usr/lib/viseron" -type d -name "__pycache__" -exec rm -rf {} +
}
