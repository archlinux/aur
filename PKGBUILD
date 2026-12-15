pkgname=home-assistant
pkgdesc='Open source home automation that puts local control and privacy first'
pkgver=2026.12.2
pkgrel=2
epoch=1
arch=('any')
url='https://home-assistant.io/'
license=('Apache-2.0')
depends=(
  'bluez-libs'
  'ffmpeg'
  'gcc'
  'lapack'
  'libffi'
  'libjpeg-turbo'
  'libtiff'
  'openjpeg2'
  'openssl'
  'python'
  'python-orjson'
  'tzdata'
  'zlib'
)
optdepends=(
  'go2rtc: WebRTC camera streaming'
)
makedepends=(
  'python-build'
  'python-setuptools'
  'python-wheel'
)
install=$pkgname.install
source=(
  "${pkgname}-${pkgver}.tar.gz::https://github.com/home-assistant/core/archive/${pkgver}.tar.gz"
  'home-assistant.service'
  'home-assistant.sysusers'
  'home-assistant.tmpfiles'
  '01-allow-managed-go2rtc-in-non-docker.patch'
  '02-constrain-pycryptodome-v3.patch'
)
sha512sums=('54154b5dff5ecba1d7ee0d6732675b4c34747e13c351acc98932bdd2940dcb4e15d2872da7235288b8adeb26e4ed968dcfd829ff845aa723374b72307c6d0ad5'
            'd97e1d3718ab89542ac6dbf7a58157a91a74cb3d0b0f1f7c0889bcfba3da5dd120567c1551e7462f51a78cd9049990dfc7aa48828a1c3d6c389f1c2a93cedf13'
            'ec05b47011adea19ee71a7793968c20a95648f45e581dab1462faec85ff31d968acd5eac35729e52c46a7eeb046a2961093283160167622d4da9773562ec8273'
            '3e93118c84954f829767dc71ce534c5d02c1c95fc8748714c7a2df28a3a297f59962f8fb7cddf721987eb97d62feabb25acda5d38209e365646ca4a4ef4356e3'
            '8fde61cdac428107a073f6f1405d2b464c9130593c8b25ab3372668e860044271dc4f8a183d3fecc87385631114eb0400c7e27303e961845631268ed1b3a879d'
            'd7f114df923463bda7ab0f4036a867a7a88b80943de81b50827cee322893ba75faa7b5e439b4edfcb9bfddc8d549c2da9bc29406ddf4e5dcc1ce93ba15217fa5')
b2sums=('befcf3d02e6b551c712f11b6a52a29455ef584fc3951ab582b4241626c00fd1932c2892e4fb0f7959ad8dfa9d01a40797320c275fc60d8bcf833b6d488a23e9e'
        '4a4f548ce5b9961bba71d3e81db49da306b2b42019ba982f9123456e12cb33e9a3d50bed6fbacbecfe3c9a6cb8467f7d91948535e512361fcb125857987ea167'
        '8a023a2215712044fb5115d1b81e55fad2c74f2e836cfe7f3f1e7c3778e4903c25ba7e429aedfd74b566be542aa50ea0d486b616c6d5b0315d993a9599e454f8'
        'c4896b5bf2ecee2eb952899e7431a19a2e49c08f414887dfa054e9827b5cbeb88f223c99ac610acc0c11e34c7bf9a7892efea67fbf6ff13c7a27fe4e03f619b9'
        '60a2b7c1b788ab764abc374697975a5532583948a08406154392bfceb3d718f9fb4da6e50b62f9dca8e13f716aaf622b605c2cc3d1e2174994d5eeabb8818526'
        'a17778a610791c3436ed889c615e90d566f66114663de77e6a6e4464c9f19850c48899762cc06adead8e39ccb60569adefc2326e49945b34d33decea81566fda')

prepare() {
  # update version in service file
  sed "s/@VERSION@/${pkgver}/" -i home-assistant.service

  cd "core-${pkgver}"

  # Unpin setuptools and cffi
  sed -i 's/"setuptools==[^"]*"/"setuptools"/' pyproject.toml
  sed -i '/^cffi==/d' homeassistant/package_constraints.txt script/gen_requirements_all.py

  # Apply all patches in order
  local patch
  for patch in "$srcdir"/*.patch; do
    if [ -f "$patch" ]; then
      msg2 "Applying patch: $(basename "$patch")"
      patch -p1 -i "$patch"
    fi
  done
}

build() {
  cd "core-${pkgver}"
  python -m script.translations develop --all
  python -m build --wheel --no-isolation
}

package() {
  install -Dm 644 "core-${pkgver}"/dist/*.whl -t "${pkgdir}"/usr/share/home-assistant/
  install -Dm 644 home-assistant.service -t "${pkgdir}"/usr/lib/systemd/system/
  install -Dm 644 home-assistant.sysusers "${pkgdir}"/usr/lib/sysusers.d/home-assistant.conf
  install -Dm 644 home-assistant.tmpfiles "${pkgdir}"/usr/lib/tmpfiles.d/home-assistant.conf
}

# vim: ts=2 sw=2 et:
