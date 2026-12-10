# easytier-pre-bin

[EasyTier](https://github.com/EasyTier/EasyTier) 的 **pre-release** 渠道预编译包：上游 releases 列表中最新的 prerelease（排除滚动的 nightly）。
一个包含 `easytier-core`、`easytier-cli`、`easytier-web`、`easytier-web-embed` 四个二进制，
以及五种 shell 补全、systemd 模板单元 `easytier@.service`。

与稳定版的 `easytier` / `easytier-core` / `easytier-cli` / `easytier-web` 互斥（`provides` 对齐这些名字），
也与 AUR 上已有的 `easytier-bin`、`easytier-git`、`easytier-core-git`、`easytier-cli-git`、`easytier-web-git` 互斥，
以及另一渠道 `easytier-nightly-bin`。支持 x86_64、aarch64、riscv64、loong64。

## 使用

```bash
paru -S easytier-pre-bin
sudo cp /usr/share/doc/easytier-pre-bin/config.example.toml /etc/easytier/office.toml
sudoedit /etc/easytier/office.toml            # 填 network_name / network_secret / peer
sudo chgrp easytier /etc/easytier/office.toml && sudo chmod 640 /etc/easytier/office.toml
sudo systemctl enable --now easytier@office   # 配置文件 /etc/easytier/<实例名>.toml
```

服务以 `easytier` 用户运行（sysusers 创建），仅保留 `CAP_NET_ADMIN`、`CAP_NET_BIND_SERVICE`、`CAP_NET_RAW`。
`/etc/easytier` 由 tmpfiles 创建，权限 0750 root:easytier，配置里有网络密钥，请保持不可被其他用户读取。

## 打包说明

- 上游 zip 的二进制全部静态链接，包无运行时依赖。
- 单元、sysusers 与示例配置参照 Arch 官方 `easytier` 包，区别：这里是模板单元，配置读 `/etc/easytier/%i.toml`。
- 许可证 LGPL-3.0，`LICENSE` 取自上游仓库。
