# my-skills

我自己在用的 Claude Code skill。目前有一个：**weekly-report（周报）**。

## 一分钟上手

需要先装好 [Claude Code](https://claude.com/claude-code) 和 [uv](https://docs.astral.sh/uv/)。

1. 在终端运行：

   ```bash
   git clone https://github.com/Pluviobyte/my-skills.git
   mkdir -p ~/.claude/skills
   cp -R my-skills/skills/weekly-report ~/.claude/skills/
   ```

2. 打开 Claude Code，说：“把 weekly-report 这个 skill 里的 /Users/Shared/gh/试用间 全部换成 <你的文件夹路径>”。
3. 在你的文件夹里新建 `本周资料`，把这周的文件放进去。
4. 对 Claude Code 说：“写周报”。

第一次写周报时，Claude 会先问你要不要安装转换工具（约 256 MB），同意后才会装，下载时间另算。

详细说明见下面的[怎么装](#怎么装)和[怎么用](#怎么用)。

## 这是什么

把一周的资料丢进一个文件夹，对 Claude Code 说一句“写周报”，它会：

1. 把 PDF、Word、PPT、Excel 在本机转成文字；
2. 对照原文件检查有没有漏字；
3. 写成一份简短的周报，并列出需要你确认的地方。

资料里没写的内容会标“待定”，不会替你猜；几份资料说法不一致时会来问你。

**关于隐私：** 转换文件这一步全程在你的电脑上完成，不用云服务。但写周报时，Claude 需要读转换出来的文字，这些文字会发送给 Claude 的服务。不能外传的资料请不要放进去。

## 长什么样

写出来的周报是这个样子（内容是编的，只作示例）：

```markdown
# 本周周报

本周完成了新手教程第一期的初稿，封面还在修改。

## 做了什么

- 新手教程第一期完成初稿（小王）。
- 封面出了两版，正在修改（待定）。

## 遇到的问题

- 录屏声音偏小，换麦克风后重录。

## 下周计划

- 周三前定稿并发布第一期。
```

仓库里主要的文件：

```text
skills/weekly-report/
├── SKILL.md              给 Claude 看的步骤和写法要求
└── scripts/
    ├── convert.py        转换文件并检查漏字
    └── requirements.txt  转换工具需要的组件
```

## 怎么装

需要先有 [Claude Code](https://claude.com/claude-code) 和 [uv](https://docs.astral.sh/uv/)（用来安装转换工具）。下面的命令适用于 macOS 和 Linux，我只在 macOS 上用过。

**1. 下载，并复制到 Claude Code 的 skill 文件夹**

```bash
git clone https://github.com/Pluviobyte/my-skills.git
mkdir -p ~/.claude/skills
cp -R my-skills/skills/weekly-report ~/.claude/skills/
```

**2. 改成你自己的工作文件夹（必须做）**

`~/.claude/skills/weekly-report/SKILL.md` 里写的是我电脑上的路径 `/Users/Shared/gh/试用间`，一共三处，请全部换成你自己的文件夹。也可以直接对 Claude Code 说：

> 把 weekly-report 这个 skill 里的 /Users/Shared/gh/试用间 全部换成 <你的文件夹路径>

**3. 转换工具不用手动装**

第一次写周报时，Claude 会先列出要装什么、装在哪里、占多大（约 256 MB），你同意后才会安装。

## 怎么用

开始之前，请先完成上面“怎么装”的第 1、2 步。

### 第 1 步：放资料

在你的工作文件夹里新建 `本周资料` 文件夹，把这周的文件放进去。里面可以再分子文件夹，会一起读取。

| 类型 | 能处理的格式 | 会自动检查漏字吗 |
| --- | --- | --- |
| PDF | `.pdf` | 会 |
| Word、PPT、Excel | `.docx`、`.pptx`、`.xlsx` | 会 |
| 其他文字类文件 | `.txt`、`.md`、`.csv`、`.html`、`.htm`、`.json` | 不会，由 Claude 打开原文件再看一遍 |

其他格式会跳过，并告诉你是哪个文件。老版本的 `.doc`、`.ppt`、`.xls` 也不支持，请先另存为新格式。

每周开始前，记得把上周的资料换成这周的。如果文件看起来还是上周的，Claude 会先问你。

### 第 2 步：说一句话

打开 Claude Code，说：

> 写周报

也可以说得更具体，比如：

- 只转文字：“把本周资料转成文字”
- 换个文件夹：“用 <文件夹路径> 里的资料写周报”

第一次使用时，Claude 会先列出要安装的东西，你同意后才会装。

### 第 3 步：看结果

Claude 会在回复里贴出周报全文，并列出需要你确认的地方：

- **标了“待定”的**：资料里没写负责人、时间或处理办法。
- **说法不一致的**：几份资料互相矛盾，需要你来定。
- **可能过时的**：资料写好之后，事情可能又有了新进展。

直接回复就能改，比如：“封面由小王负责，周五前完成，帮我补上。”

### 文件都在哪里

```text
你的工作文件夹/
├── 本周资料/        你放进去的原始文件，不会被改动
├── 本周周报.md      写好的周报
├── 往期周报/        以前的周报
├── notes/           这次转换出的文字
│   └── 往期/        以前转换出的文字
└── markitdown/      转换工具
```

再次运行时，旧的周报和文字会自动移到“往期”文件夹，不会被覆盖。

### 常见情况

| 你看到的 | 意思 | 怎么办 |
| --- | --- | --- |
| 有图片，图中文字未转出 | 图片里的字认不出来 | 图里有重要内容的话，把文字告诉 Claude |
| 结果是空的，可能是扫描件 | 扫描件认不出字 | 换成能选中文字的版本，或把要点打成文字放进去 |
| 漏字 | 有些字没有转出来 | Claude 会对比原文件，告诉你漏了什么 |
| 跳过 | 不支持这种格式 | 另存为上面表格里的格式 |
| 失败 | 文件可能损坏或加了密码 | 确认文件能正常打开，去掉密码后再试 |

### 改成你喜欢的写法

想换周报的格式或语气，直接改 `~/.claude/skills/weekly-report/SKILL.md` 里的“写周报”一节，或者让 Claude 帮你改，比如：“以后周报里的下周计划最多写三条，帮我改到 weekly-report 这个 skill 里。”

## 许可证

[MIT](LICENSE)：可以自由使用、修改和分发，保留版权声明即可。
