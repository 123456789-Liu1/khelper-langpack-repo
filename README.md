# khelper 外部语言包仓库模板

这个仓库只放 **khelper 外部语言包**，不允许放脚本、二进制或任何会被执行的代码。

> **红线**：khelper 是学习/速查工具，不是渗透工具。语言包是纯 JSON 数据；下载、安装、应用语言包都不会执行渗透命令，也不会探测目标或生成攻击载荷。

## 目录结构

```text
.
├── README.md
├── manifest.json
├── packs/
│   └── fr_FR.json        # 示例语言包（骨架，未覆盖字段回退英文）
└── tools/
    └── build_manifest.py # 生成器：扫描 packs/*.json 并计算 SHA256
```

## 语言包格式

文件名必须是语言代码，例如 `ja_JP.json`、`ko_KR.json`、`fr_FR.json`。

```json
{
  "meta": {
    "language": "fr_FR",
    "name": "Français",
    "version": "1.0.0",
    "min_cli": "4.0.0",
    "max_cli": "4.9.9",
    "fallback": "en_US"
  },
  "ui": {
    "分类": "Catégorie",
    "常用参数": "Paramètres courants"
  },
  "categories": {
    "信息收集": "Collecte d'informations"
  },
  "tools": {
    "nmap": {
      "summary": "...",
      "params": {
        "-sS": "..."
      }
    }
  }
}
```

说明：

- `ui` 的键使用 khelper 中文原文，例如 `分类`、`常用参数`、`语言包安装成功`。
- `tools` 的键是工具名小写，例如 `nmap`。
- 未翻译的 `ui`、`tools` 字段会回退到内置英文包；再缺失才回退中文基线。
- `meta.language` 必须与文件名一致。
- `min_cli` / `max_cli` 用于版本兼容检查。

## 发布流程

1. 把新语言包放进 `packs/`。
2. 运行生成器：

   ```sh
   python3 tools/build_manifest.py
   ```

3. 提交 `packs/*.json` 和 `manifest.json`。
4. 在 khelper 中设置下载源，任选其一：

   ```sh
   # 直接给仓库地址（默认读取 main 分支的 packs 目录）
   khelper config pack_source https://github.com/OWNER/REPO

   # 或给 raw 目录地址
   khelper config pack_source https://raw.githubusercontent.com/OWNER/REPO/main/packs

   # 或给 /tree/ 地址，khelper 会自动转换成 raw
   khelper config pack_source https://github.com/OWNER/REPO/tree/main/packs
   ```

5. 查看解析结果：

   ```sh
   khelper lang source
   ```

6. 安装语言包：

   ```sh
   khelper lang install fr_FR
   khelper lang use fr_FR
   ```

## 失败行为

- 未配置下载源：明确提示如何配置，或改用本地文件安装。
- 仓库不存在、网络不通、HTTP 错误：明确提示，不崩溃；已装语言完全不受影响。
- `manifest.json` 缺少该语言：`manifest 中没有该语言`。
- SHA256 不匹配：拒绝安装。
- 包内语言代码不匹配 / 版本不兼容 / 结构不合法：拒绝安装。
- 内置语言包 `zh_CN`、`en_US` 不可覆盖、不可删除。

## 本地离线安装

即使没有GitHub，也能直接安装本地 JSON：

```sh
khelper lang install ./fr_FR.json
# 或
khelper lang install fr_FR --file ./fr_FR.json
```

本地安装同样会校验语言代码、版本和结构；但没有 manifest，因此不做 SHA256 比对。
