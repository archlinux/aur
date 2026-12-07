pkgname=viseron
pkgver=3.7.0
pkgrel=3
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

)
b2sums=('fa3e0be224975934ab06ff81c0559d1450695f196bb06737d01d33c9ecef26055818ee44f5c4e4d96a348de93248ee1bb49ceafb9583e3350b648986047fafdc'
        '45897a2392b7b84a630999ba6c9680754c0902cdd0907ef3a26a3a36f761ed479dc1fa6d21262d93081c92bbe1852efadde85542f67c31f5a63e2a75da628208'
        'd18fa4f5b705d9d66d0f44dc3bc2fa5f62e6c1f776d231522d8cc9a769435bc6f9a3f532c3aaf7f267a2300dc4418a3a5217c865a5891361c783979b31e47171'
        'bf5c9abe11e112157d67e267fc906702ee13ce6937cf31a3a434acc55f45f0fcb09488a21391d8f8e15968da59b3e5b3caa9dc1b94a9371cedf5fd1ab08fc629'
        '9f7963c50af8ced548f868a3a2d6bfe7819feb9870244ef5efd8b22bdbe9465b4eece7f2208482b272bb3c8f91c1fe48fe9c85f4e1f3b213be93edfd9a0eea8e'
        'a452832d65227f565bc18ca5a6bc0dfc3cb59a82ba44dbf5d788d4809b6e44c42445c760357dc48d5074d0d3131607eac8b47dfd1b46e29bd84f25c189b4cd65'
        '8869068c2d23078adc84670b30c8db39754e4cc07f115cf74060dfc1b2037ff9aaacbda56a295b4d9f10314e026f575ac8d1794a60ea43da52adf94294473ea1'
        'e1c6fc896c8eeaffe2b57c856195ddddaaa938da01d234f13de64cba4bfef9ae857236b9f6c050a591dd963089aedc553ed32f38185853ac82907ff766b37087'
        '0dde6b537f74d01a5c02e884bc924aa1c01a2218cf34214e2e1f064bd6f2fb8eb6ec20665c45e6e105d80ff6188771bd4cc63486414ecf9c7350471a1a859833'
        '4e19ad69b8761e8ea003f53a4d7ac48134b97cce37b4ce996b433380db9520697635b4b58930fbca7299e8b5faea10105d71dba5c1952f9367cb473a604ce26b'
        'f052676d02382fa35cddd463cb43d985c9d7cd4d8c0ac1043eb157e4a4984db7e27d451e9123f879997608ca3607aa72fd785dad1ff88188f9c6ffdb10709cac'
        '0f3dc0335fc58d46ec957e91064a1d7e506c9abaa861387aac14dbf6a98cda1a1f89b0d89a2f038a47f7b91fc223cc91dda1218c8fa78e2104a93147effc2da4')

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
  sed -i '/^\(dlib\|psycopg2-binary\)[<=>]/d' requirements.txt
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
