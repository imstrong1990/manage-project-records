# Manage Project Records

这是一个给 Codex 用的 skill，用来把长期项目中的零散信息沉淀成可追踪、可回看的项目记录系统，而不是让关键信息只留在某一次对话里。

它适合把这些内容持续整理下来：

- 每天做了什么
- 收到了什么资料
- 提交了什么成果
- 开了什么会
- 甲方或合作方确认了什么
- 提了哪些修改要求
- 还有哪些待办、风险和阻塞
- 每周或每阶段的总结

## 解决什么问题

很多项目工作的信息会分散在：

- 聊天记录
- 会议纪要
- PPT
- PDF 和图纸
- Excel
- 各种临时文件夹

时间一长，就很难快速回答这些问题：

- 这个项目到底收过什么资料？
- 哪天发过什么成果？
- 甲方什么时候确认了哪个方向？
- 还有哪些事没做完？
- 这周到底推进了什么？
- 当前最大的风险是什么？

这个 skill 的作用，就是在本地建立一套轻量但持续的项目档案系统。

## 适合的场景

尤其适合：

- 建筑设计项目
- 规划与咨询项目
- 设计交付型工作
- 甲方/业主沟通跟踪
- 项目归档与交接准备
- 周报与阶段总结

## 主要能力

- 在现有项目目录中创建项目记录骨架
- 维护项目大记事
- 维护关键时间线
- 维护待办清单
- 维护风险与问题清单
- 生成阶段纪要
- 生成周报
- 生成适合 Word / Excel 使用的 Office 文件

## 默认输出结构

公开版默认把 Office 文件放在项目记录根目录，把自动化源文件放进隐藏的 `_source` 目录。

你能直接看到和使用的文件：

- `00-项目概览.docx`
- `01-项目大记事.xlsx`
- `02-关键时间线.docx`
- `03-阶段纪要/`
- `04-周报/`
- `05-相关文件索引.docx`
- `06-待办清单.xlsx`
- `07-风险与问题清单.xlsx`

自动化底层文件：

- `_source/`

## 使用流程

1. 在现有项目文件夹内创建 `项目记录`
2. 每天把发生的事情用自然语言告诉 Codex
3. 让 Codex 自动整理成结构化项目记录
4. 持续同步时间线、待办和风险
5. 按需生成周报和阶段纪要

## 示例提示词

```text
Use $manage-project-records to create a record system for this new project.
```

```text
帮我记录今天的项目更新：收到了什么、发出了什么、确认了什么、要求改什么、还有哪些待办。
```

```text
根据当前项目记录目录，生成本周周报。
```

## 安装方式

把 skill 文件夹复制到 Codex 的 skills 目录：

- Windows：`%USERPROFILE%\.codex\skills\manage-project-records`

如果 Codex 没有自动识别，重启一次即可。

## 仓库结构

```text
manage-project-records-github-share/
├─ README.md
├─ README.zh-CN.md
├─ LICENSE
├─ .gitignore
├─ skill/
│  └─ manage-project-records/
└─ examples/
```

## 主要文件

- `skill/manage-project-records/SKILL.md`
- `skill/manage-project-records/agents/openai.yaml`
- `skill/manage-project-records/scripts/create_project_record_scaffold.py`
- `skill/manage-project-records/scripts/render_project_record_office.py`
- `skill/manage-project-records/assets/project-scaffold/`

## 自定义说明

这个公开版保持通用。

如果你自己的工作流有固定规则，比如项目目录总是在某个盘符、命名方式固定、项目编号规则固定，可以在安装后再修改 `SKILL.md` 里的偏好说明。

## 当前状态

这个 skill 已在本地做过有效性校验，并测试过 Office 版项目记录文件的生成。

