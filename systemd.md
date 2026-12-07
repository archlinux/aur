# Alma Server（alma-server-bin）

装上即可用，默认全内置。启用：

```sh
systemctl --user enable --now alma-server         # 自己的账户
sudo systemctl enable --now alma-server@user      # 系统模板，指定用户
```

- 默认：127.0.0.1:23001、数据 ~/.local/share/alma、自动更新开、工具审批 auto。
- 改默认：`systemctl edit alma-server`（或 `alma-server@user`）里写
  `Environment=ALMA_PORT=23002` / `ALMA_DATA_DIR=...` / `ALMA_AUTO_UPDATE=0` / `ALMA_TOOL_APPROVAL=ask`。
  `ALMA_PORT` 只填端口号（主机固定 127.0.0.1）。
- 配对：`alma-server pair --token <token>`（token 从 community.alma.now 复制），扫码一次，状态存数据目录，重启不丢。
- 日志：`journalctl --user -u alma-server` 或 `journalctl -u alma-server@user`。