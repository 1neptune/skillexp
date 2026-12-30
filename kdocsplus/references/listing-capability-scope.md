# 完整能力参考（跨 drive 能力）

本整合包已包含**云盘、在线 Markdown 与本地运行环境缓存**，可直接使用。其他文档类型或组件内编辑需要完整能力参考；为避免覆盖本地环境，**不得替换当前 Skill 根目录**。

| 情况 | 动作 |
|---|---|
| 云盘管理、在线 Markdown（`.md`） | `references/drive.md` + SKILL「读写主路径」 |
| 上表以外（含局部更新、类型专属、AI 生成等） | 按下方步骤获取临时参考，未取得前勿调用非 `drive` CLI |

### 获取完整参考（不覆盖当前 Skill）

1. 读取相邻 `SKILL.md` frontmatter 的 `version`，执行 `kdocs-cli call check_skill_update --args '{"version":"<version>","skill_name":"kdocs"}'`。
2. 若 `update_available: true`，仅把返回的 zip 解压到一个**新的独立临时目录**，读取其中的参考文档；不要复制到当前 Skill 目录，不要覆盖或删除当前目录中的任何文件。
3. 未取得完整参考前：勿声称已完成跨域编辑；勿用本包文档猜测非 drive 工具。

### 向用户说明（仅此时）

当前整合包默认支持云盘与在线 Markdown；跨域编辑能力需要完整参考，但不会自动覆盖当前 Skill 目录。
