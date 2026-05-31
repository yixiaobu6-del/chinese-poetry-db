# Chinese Poetry DB - 中文诗歌结构化数据集

> 结构化唐诗宋词数据集，适用于 NLP、文学分析、教育应用

---

## Features / 功能特点

| 功能 | 说明 |
|------|------|
| 标准化格式 | 统一 JSON 结构，字段规范完整 |
| 覆盖广泛 | 包含唐、宋、五代等主要朝代作品 |
| 元数据丰富 | 每首诗人标题、作者、朝代、正文、注释、背景信息 |
| 即用型工具 | 开箱即用的检索和分析 Python 脚本 |
| 诗人数据 | 含诗人简介、生卒年、风格流派、代表作 |
| 标签系统 | 按主题标签分类，便于筛选 |

## Installation / 安装

```bash
# 克隆仓库
git clone https://github.com/yourusername/chinese-poetry-db.git

cd chinese-poetry-db

# Python 3.6+ 即可运行
python scripts/search.py --help
```

## Usage / 使用方法

### 命令行搜索

```bash
# 搜索关键词
python scripts/search.py "明月"

# 按作者搜索
python scripts/search.py --author "李白"

# 按朝代搜索
python scripts/search.py --dynasty "唐"

# 统计信息
python scripts/stats.py
```

### 数据结构

#### 诗歌数据 (poetry_sample.json)

| 字段 | 类型 | 说明 | 示例 |
|------|------|------|------|
| id | string | 唯一标识符 | "poem_001" |
| title | string | 诗歌标题 | "静夜思" |
| author | string | 作者姓名 | "李白" |
| dynasty | string | 朝代 | "唐" |
| content | array[string] | 正文（每句一个元素） | `["床前明月光", "疑是地上霜"]` |
| notes | string | 注释/赏析 | "这是一首描写思乡之情的小诗" |
| type | string | 类型 | "诗" |
| style | string | 风格 | "五言" |
| tags | array[string] | 主题标签 | `["思乡", "月亮", "夜晚"]` |
| background | string | 创作背景 | "李白于秋夜在扬州旅舍所作" |

#### 诗人数据 (poets.json)

| 字段 | 类型 | 说明 | 示例 |
|------|------|------|------|
| id | string | 唯一标识符 | "poet_001" |
| name | string | 姓名 | "李白" |
| dynasty | string | 朝代 | "唐" |
| birth_year | int | 生年 | 701 |
| death_year | int | 卒年 | 762 |
| style | string | 风格流派 | "浪漫主义" |
| 代表作 | array[string] | 代表作标题列表 | `["静夜思", "将进酒", "望庐山瀑布"]` |

### Python 模块使用示例

```python
import json

# 加载诗歌数据
with open('data/poetry_sample.json', 'r', encoding='utf-8') as f:
    poems = json.load(f)

# 搜索含"月"的诗句
moon_poems = [p for p in poems if '月' in ' '.join(p['content'])]
print(f"含\"月\"字的作品有 {len(moon_poems)} 首")

# 按作者分组统计
from collections import Counter
author_count = Counter(p['author'] for p in poems)
for author, count in author_count.most_common(5):
    print(f"{author}: {count}首")
```

### 数据统计

| 统计项 | 数量 |
|--------|:----:|
| 诗歌总数 | 50+ |
| 诗人总数 | 20+ |
| 覆盖朝代 | 唐、宋、五代 |
| 最大诗人 | 李白（存诗近千首） |

## Contributing / 贡献

参见 [CONTRIBUTING.md](CONTRIBUTING.md)

欢迎贡献：
- 补充诗歌数据
- 改进检索脚本
- 添加更多诗人信息
- 报告数据错误

## License / 许可证

MIT License - 参见 [LICENSE](LICENSE)

---

> 版本：1.0.0 | 更新日期：2026-05-30