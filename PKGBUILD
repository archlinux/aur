# Maintainer: Marc Straube <email@marcstraube.de>

pkgname=foundryvtt-signpost
pkgver=0.1.0
pkgrel=1
pkgdesc='Self-hosted status page showing the world and game system of each Foundry VTT server'
arch=('any')
url='https://github.com/marcstraube/foundryvtt-signpost'
license=('MIT' 'OFL-1.1')
depends=('nodejs>=22')
backup=('etc/foundryvtt-signpost/config.json')
install=foundryvtt-signpost.install
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz"
        'foundryvtt-signpost.sysusers'
        'foundryvtt-signpost.tmpfiles')
sha512sums=('7f4e7250244ef3da6c985d4fa4a8e8dbe2c1e319ec79562f236181202d8485d2531f999a03fdaddbfd7d217ff023d51a3e64762e975a38fbfa37cfa3ce645acf'
            '0918483e5025d5cf4cdb1588e02c4512ce3a8ac653875577acc2fab57c767ae9ecb07e7115a3dce3fe99dd6e29be98e25911bcada23f8e1075eae72ae6c324ec'
            'f05450ba9550049072ceb5758ceb9df22017c5db17335f838749b454f770ec20b524762ed2b0fe9eb78169685572d0a74a2143e462c3a8fcc84b13c4a539e92d')

check() {
  cd "${pkgname}-${pkgver}"
  node --test 'test/*.test.mjs'
}

package() {
  cd "${pkgname}-${pkgver}"

  local share="${pkgdir}/usr/share/${pkgname}"
  install -dm 755 "${share}"
  cp -r --no-preserve=ownership collector public "${share}/"
  find "${share}" -type d -exec chmod 755 {} + -o -type f -exec chmod 644 {} +

  # Upstream unit, pointed at the package paths and without the manual install notes.
  sed -e "s|/opt/${pkgname}|/usr/share/${pkgname}|g" \
      -e '1,/^\[Unit\]/{/^#/d;/^$/d}' \
      "deploy/${pkgname}.service" > "${pkgname}.service"
  install -Dm 644 "${pkgname}.service" "${pkgdir}/usr/lib/systemd/system/${pkgname}.service"

  install -Dm 644 "${srcdir}/${pkgname}.sysusers" "${pkgdir}/usr/lib/sysusers.d/${pkgname}.conf"
  install -Dm 644 "${srcdir}/${pkgname}.tmpfiles" "${pkgdir}/usr/lib/tmpfiles.d/${pkgname}.conf"

  install -Dm 640 config.example.json "${pkgdir}/etc/${pkgname}/config.json"
  install -dm 755 "${pkgdir}/etc/${pkgname}/custom"

  install -Dm 644 -t "${pkgdir}/usr/share/doc/${pkgname}" README.md CHANGELOG.md config.example.json
  for conf in deploy/*.example.conf; do
    sed "s|/opt/${pkgname}|/usr/share/${pkgname}|g" "${conf}" \
      | install -Dm 644 /dev/stdin "${pkgdir}/usr/share/doc/${pkgname}/${conf#deploy/}"
  done

  install -Dm 644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm 644 public/fonts/OFL.txt "${pkgdir}/usr/share/licenses/${pkgname}/OFL.txt"
}
