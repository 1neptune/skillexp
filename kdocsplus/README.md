# kdocsplus

面向金山文档（WPS 云文档 / Kdocs）的增强版 DSH Skill。在保留云盘与在线 Markdown 标准能力的基础上，补充了 Markdown 请求参数生成、本地运行环境预检以及更稳妥的版本升级流程。

## 功能概览

- **云盘与在线 Markdown**：通过 `kdocs-cli` 搜索、读取、新建和管理云盘文件，处理在线 Markdown 文档。
- **请求参数生成**：附带 `scripts/kdocs_md_payload.py`，可从本地 Markdown 文件生成 `create-file-with-content` 所需的 JSON 参数文件。
- **本地环境维护**：自动完成本地环境自检与兼容性缓存准备，使后续文档操作环境保持就绪。
- **稳妥的版本处理**：需要完整能力参考时，仅将参考包解压到独立临时目录查阅，不覆盖当前 Skill 目录，避免本地配置丢失。
- **跨平台安装**：提供 PowerShell、Shell 和 Node.js 三种安装方式。

## 目录结构

```text
kdocsplus/
├─ SKILL.md                 # Skill 入口与操作规范
├─ README.md                # 功能说明
├─ _icon.png                # Skill 图标
├─ _skillhub_meta.json      # 来源与版本元数据
├─ references/              # 云盘、Markdown、认证等参考文档
└─ scripts/                 # 安装脚本、请求参数生成与本地环境维护
```

## 使用方式

1. 将 `kdocsplus` 放入 DSH 的 `.dsh/skills/` 目录，然后新开会话加载。
2. 首次使用会自动完成本地环境自检与兼容缓存准备。
3. 尚未安装 `kdocs-cli` 时，运行 `scripts/` 下对应平台的安装脚本。
4. 运行 `kdocs-cli auth login`，或通过 `kdocs-cli auth set-token "<token>"` 配置凭据。
5. 创建在线 Markdown 前，可使用 `python scripts/kdocs_md_payload.py --title "<标题>" --file <本地Markdown> --out payload.json` 生成参数文件。
6. 在对话中直接描述金山文档任务，例如搜索云盘文件、读取分享链接或新建在线 Markdown。

## 能力范围

默认包支持云盘管理和在线 Markdown 的读取与新建。Word、Excel、PPT、智能文档、多维表等高级文档能力需要完整能力参考，处理方式见 `references/listing-capability-scope.md`。
