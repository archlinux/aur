# Maintainer: clague <93119153+clague@users.noreply.github.com>
pkgname=antigravity-translucent
pkgver=0.4.4
pkgrel=1
pkgdesc='True compositor-level semi-transparent background patch for Antigravity App (synced with Aether)'
arch=('any')
url='https://github.com/clague/agy-aether'
license=('MIT')
depends=('antigravity' 'python')
install="${pkgname}.install"
source=(
    'runtime.cjs'
    'patch-asar.py'
    'antigravity-translucent'
    '90-antigravity-translucent.hook'
    'config.example.json'
    'LICENSE'
)
sha256sums=('1f1b774ba823410091f048f26fd2528ce9855881c2d544bedb68a532b9991fef'
            '2930fa67f8806664a8608854afdfaa87b8945851648ec4a376ef1c6172c79348'
            '383d41ad44347018cbb99e1339b8c59e7e0daf9c719a4070feb5ba92ce3b0317'
            'fa5e15297ee4a7afc124ce10ac3530422e59f4a76d523bc2ff9309481888ae6a'
            '0afea323a4cc66aa6a8eb5ecaf308721cb451109682d65113da914feeaa883cf'
            '5f8f7b043d167461ae397248c253c38bf7dc99c87a781aa89b051b5d9fe6905c')

package() {
    install -Dm644 "${srcdir}/runtime.cjs" "${pkgdir}/usr/lib/${pkgname}/runtime.cjs"
    install -Dm755 "${srcdir}/patch-asar.py" "${pkgdir}/usr/lib/${pkgname}/patch-asar.py"
    install -Dm755 "${srcdir}/antigravity-translucent" "${pkgdir}/usr/bin/${pkgname}"
    install -Dm644 "${srcdir}/90-antigravity-translucent.hook" "${pkgdir}/usr/share/libalpm/hooks/90-${pkgname}.hook"
    install -Dm644 "${srcdir}/config.example.json" "${pkgdir}/usr/share/doc/${pkgname}/config.example.json"
    install -Dm644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
