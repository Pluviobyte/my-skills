# my-skills

我自己在用的 Claude Code skill。目前有一个：**weekly-report（周报）**。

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

1. 在你的工作文件夹里新建 `本周资料` 文件夹，把这周的文件放进去。
2. 打开 Claude Code，说“写周报”。
3. 看一遍它列出的待确认事项，补上标了“待定”的地方。

写好的周报保存在工作文件夹里的 `本周周报.md`，转换出的文字在 `notes/`。原始资料不会被改动；再次运行时，旧的周报和文字会移到“往期”文件夹，不会被覆盖。

需要留意：

- 图片里的字和扫描件认不出来，Claude 会提醒你。
- 想换周报的格式或语气，直接改 `SKILL.md` 里的“写周报”一节，或者让 Claude 帮你改。

## 许可证

[MIT](LICENSE)：可以自由使用、修改和分发，保留版权声明即可。
