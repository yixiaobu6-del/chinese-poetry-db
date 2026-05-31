#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Chinese Poetry DB - 诗歌检索工具

用法:
    python search.py "关键词"           # 在标题、正文、注释中搜索
    python search.py --author "李白"    # 按作者搜索
    python search.py --dynasty "唐"     # 按朝代搜索
    python search.py --type "词"        # 按类型搜索（诗/词/曲）
    python search.py --tag "思乡"       # 按标签搜索
"""

import json
import argparse
import sys
import os
from typing import List, Dict, Any


def load_data(filename: str) -> List[Dict[str, Any]]:
    """加载数据文件"""
    data_path = os.path.join(os.path.dirname(__file__), '..', 'data', filename)
    try:
        with open(data_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"错误: 找不到数据文件 {data_path}")
        return []
    except json.JSONDecodeError:
        print(f"错误: 数据文件格式错误 {data_path}")
        return []


def highlight(text: str, keyword: str) -> str:
    """高亮显示关键词"""
    if not keyword:
        return text
    return text.replace(keyword, f"\033[93m{keyword}\033[0m")


def print_poem(poem: Dict[str, Any], keyword: str = ""):
    """格式化打印诗歌"""
    print("=" * 60)
    print(f"【{poem['title']}】")
    print(f"作者: {poem['author']} ({poem['dynasty']})")
    print(f"体裁: {poem.get('style', '未知')}")
    print()
    for line in poem['content']:
        print(f"    {highlight(line, keyword)}")
    print()
    if poem.get('notes'):
        print(f"注释: {highlight(poem['notes'], keyword)}")
    if poem.get('tags'):
        print(f"标签: {', '.join(poem['tags'])}")
    print("=" * 60)
    print()


def search_by_keyword(poems: List[Dict], keyword: str) -> List[Dict]:
    """关键词搜索（标题、正文、注释）"""
    results = []
    keyword_lower = keyword.lower()
    for poem in poems:
        # 搜索标题
        if keyword_lower in poem.get('title', '').lower():
            results.append(poem)
            continue
        # 搜索正文
        content_str = ''.join(poem.get('content', []))
        if keyword_lower in content_str.lower():
            results.append(poem)
            continue
        # 搜索注释
        if keyword_lower in poem.get('notes', '').lower():
            results.append(poem)
            continue
        # 搜索标签
        tags = poem.get('tags', [])
        if any(keyword_lower in tag.lower() for tag in tags):
            results.append(poem)
            continue
    return results


def search_by_field(poems: List[Dict], field: str, value: str) -> List[Dict]:
    """按字段精确搜索"""
    results = []
    value_lower = value.lower()
    for poem in poems:
        field_value = poem.get(field, '')
        if isinstance(field_value, str):
            if value_lower in field_value.lower():
                results.append(poem)
        elif isinstance(field_value, list):
            if any(value_lower in str(item).lower() for item in field_value):
                results.append(poem)
    return results


def main():
    parser = argparse.ArgumentParser(
        description='Chinese Poetry DB - 诗歌检索工具',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
    python search.py "明月"              # 搜索含"明月"的诗歌
    python search.py --author "李白"    # 搜索李白的作品
    python search.py --dynasty "唐"     # 搜索唐代诗歌
    python search.py --type "词"        # 搜索词作
    python search.py --tag "思乡"       # 搜索标签含"思乡"的诗歌
        """
    )

    parser.add_argument('keyword', nargs='?', help='搜索关键词')
    parser.add_argument('--author', '-a', help='按作者搜索')
    parser.add_argument('--dynasty', '-d', help='按朝代搜索')
    parser.add_argument('--type', '-t', help='按类型搜索（诗/词/曲）')
    parser.add_argument('--tag', '-g', help='按标签搜索')
    parser.add_argument('--limit', '-l', type=int, default=20, help='限制结果数量（默认20）')

    args = parser.parse_args()

    # 加载数据
    poems = load_data('poetry_sample.json')
    if not poems:
        sys.exit(1)

    results = poems.copy()

    # 应用过滤条件
    if args.author:
        results = search_by_field(results, 'author', args.author)
    if args.dynasty:
        results = search_by_field(results, 'dynasty', args.dynasty)
    if args.type:
        results = search_by_field(results, 'type', args.type)
    if args.tag:
        results = search_by_field(results, 'tags', args.tag)
    if args.keyword:
        results = search_by_keyword(results, args.keyword)

    # 输出结果
    if not results:
        print("未找到匹配的诗歌。")
        sys.exit(0)

    total = len(results)
    if total > args.limit:
        print(f"\n找到 {total} 条结果，显示前 {args.limit} 条:\n")
        results = results[:args.limit]
    else:
        print(f"\n找到 {total} 条结果:\n")

    keyword = args.keyword or ""
    for poem in results:
        print_poem(poem, keyword)


if __name__ == '__main__':
    main()