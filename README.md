# ttf-maplemono-normal-nl

[Maple Font](https://github.com/subframe7536/maple-font)（`Maple Mono Normal NL`）开源等宽编程字体，从上游 GitHub Releases 官方归档 `MapleMonoNormalNL-TTF.zip` 打包。

## 变体说明

- **风格特点**：采用 Normal 标准字形预设，同时禁用编程连字（No Ligatures）。
- **格式特点**：静态 TrueType 字体（16 个字重与斜体独立文件），兼容不支持可变字体的应用。
- **互斥提示**：为避免同字体家族（`Maple Mono Normal NL`）在 Fontconfig 下出现静态/可变字形冲突，本包与 `ttf-maplemono-normal-nl-vf` 互斥；与其他不同家族变体可安全共存。

## 安装

```bash
paru -S ttf-maplemono-normal-nl
```

## 反馈

如遇打包问题或更新建议，欢迎在 [awsl1414/aur-packages](https://github.com/awsl1414/aur-packages) 提交 Issue 或 PR。
