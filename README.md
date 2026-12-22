# ziniao-arch

Arch Linux 打包文件，提供紫鸟浏览器的 `x86_64` 安装包。

## 安装

```bash
yay -S ziniao-arch
```

也可以在本目录中使用 `makepkg -si` 构建并安装。

软件固定使用紫鸟浏览器 6.50.11.22 官方 DEB，安装到 `/opt/ziniao`，启动命令为 `ziniao`。桌面入口注册了 `superbrowser://` 和 `superbrowserv6://` URL scheme。
