# ttf-maplemono-normal-nf-cn

[Maple Font](https://github.com/subframe7536/maple-font)（`Maple Mono Normal NF CN`）开源等宽编程字体，从上游 GitHub Releases 官方归档 `MapleMonoNormal-NF-CN.zip` 打包。

## 变体说明

- **风格特点**：采用接近 JetBrains Mono 风格的 Normal 标准字形预设，包含编程连字特性。
- **格式特点**：内嵌 Nerd Font 图标与简体中文（2:1 宽窄对齐）的静态 TrueType 字体（16 个文件）。
- **互斥提示**：为避免同字体家族（`Maple Mono Normal NF CN`）在 Fontconfig 下出现静态/可变字形冲突，本包与 `ttf-maplemono-normal-nf-cn-vf` 互斥；与其他不同家族变体可安全共存。

## 安装

```bash
paru -S ttf-maplemono-normal-nf-cn
```

## 反馈

如遇打包问题或更新建议，欢迎在 [awsl1414/aur-packages](https://github.com/awsl1414/aur-packages) 提交 Issue 或 PR。
