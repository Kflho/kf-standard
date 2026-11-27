# kf-standard

kf 的全部个人规范：文字、配图、图表、软件使用（文档管理）。规范写在这里，产物由别的 skill 生成。

## 目录

| 路径 | 内容 |
| --- | --- |
| `SKILL.md` | 五类规范的入口与边界 |
| `references/` | 各册规范原文：`writing`、`figure-types`、`figure-engine`、`style-tokens`、`design-tokens`、`indicator-wording`、`graphviz-usage`、`matlab-figures`、`chart-norms`、`doc-management` |
| `scripts/` | 规范配套的检查与工具脚本 |
| `assets/` | 模板与素材（`template.svg`、`matlab/`） |
| `tests/` | 规范配套脚本的用例 |

## 与其他 skill 的关系

| 关系 | 说明 |
| --- | --- |
| 上游 | 开发流程与闸门在 `kf-personal-development` |
| 下游 | 产物生成在 `kf-proposal-exports`（页片、PPT、文字质量优化）与 `kf-personal-service`（格式转换） |
| 相邻 | 资源、配置、仓库归属在 `kf-resources-management` |

## 使用

按 `SKILL.md` 的阶段路由读一册；产物定稿前跑对应的检查脚本。规范改动要同步各项目里照抄了这些数字的脚本与测试。
