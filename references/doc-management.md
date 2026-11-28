# 文档管理规范

本册管文档怎么读、怎么改、谁能改。文档放在哪、属于哪个仓库，见 `kf-resources-management`。

## 读取

1. 选择性读取：先读判据、步骤、约束、失败条件，这些才是要执行的内容；心态、动机、自我评价是写给人看的，读到也不照做。（人工：读文档前按本节分层核对）
2. 分层启动：先读当前项目文档的改动，其他项目与参考文档用到再读，不预先全部加载。（人工：读文档前按本节分层核对）
3. 读取入口用 `notes.py check` 与 `notes.py context`，按它列出的必读清单读，不自己猜路径。

## 写作与同步

1. 文档结构统一按项目笔记的组织：概论在前，测试在后；测试小节与功能小节同名同序。
2. Obsidian 用 locally-save 插件同步，同步冲突按该插件的规定处理，不手工合并。
3. Obsidian 的读写入口调用 `kf-personal-service` 的本地 REST / MCP，不直接改 vault 文件。
4. Zotero 条目整理的规范按 `zotero note-规范`；脚本在 `kf-personal-service` 的 `<kf-service>/scripts/docs/zotero.py`。

## 权限

| 内容 | 权限 |
| --- | --- |
| 纯机械记录（`# tests` 测试记录、同步状态） | 允许 agent 读写；只写测试事实与验证结果，不写概论、功能说明或规范 |
| 笔记核心内容（概论、功能、规范） | 只读；要改先停下报告，等用户决定 |（人工：读文档前按本节分层核对）
| 用户手写文字 | 只读，不复述、不改写 |

改笔记前 `check_note_scope.py snapshot`，改完 `check_note_scope.py check`；`# tests` 之外有变化返回 1。

## 交付前

1. 改动过的文档按 [writing](writing.md) 复查语体与格式。
2. 结构、标题层级、相对链接、非备忘录四项按 `kf-personal-development` 的文本一致性检查执行一次。
