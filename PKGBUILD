# Maintainer: Olivier Michaelis <https://github.com/oliviermichaelis/aur-packages>

pkgname=eks-node-viewer-bin
pkgver=0.7.4 # renovate: datasource=github-releases depName=awslabs/eks-node-viewer
pkgrel=2
pkgdesc="A tool to visualize dynamic node usage within an AWS EKS Kubernetes cluster"
arch=('x86_64' 'aarch64')
url="https://github.com/awslabs/eks-node-viewer"
license=('Apache-2.0')
provides=("eks-node-viewer=${pkgver}")
conflicts=('eks-node-viewer')
options=('!strip' '!debug')

source_x86_64=("eks-node-viewer-${pkgver}-x86_64::https://github.com/awslabs/eks-node-viewer/releases/download/v${pkgver}/eks-node-viewer_Linux_x86_64")
source_aarch64=("eks-node-viewer-${pkgver}-aarch64::https://github.com/awslabs/eks-node-viewer/releases/download/v${pkgver}/eks-node-viewer_Linux_arm64")

sha256sums_x86_64=('b1ca7d41485deea85c846caeccde28219fd5925a8c64585a4f87ae131b70d01a')
sha256sums_aarch64=('5f25b2f647a54a2743132c37049e2ffc34331e5a5b6bb3f24e2e523f904481d3')

package() {
  install -Dm755 "eks-node-viewer-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/eks-node-viewer"
}
