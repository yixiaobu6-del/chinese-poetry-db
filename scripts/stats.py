#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Chinese Poetry DB - 统计分析工具

用法:
    python stats.py              # 显示完整统计
    python stats.py --author     # 按作者统计
    python stats.py --dynasty    # 按朝代统计
    python stats.py --type       # 按类型统计
    python stats.py --style      # 按体裁统计
"""

import json
import argparse
import sys
import os
from collections import Counter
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


def print_bar(value: int, max_value: int, width: int = 30) -> str:
    """生成文本进度条"""
    filled = int(width * value / max_value) if max_value > 0 else 0
    return '█' * filled + '░' * (width - filled)


def print_overall_stats(poems: List[Dict], poets: List[Dict]):
    """打印总体统计"""
    print("\n" + "=" * 60)
    print("           Chinese Poetry DB 数据统计")
    print("=" * 60)

    # 基本统计
    print(f"\n📊 总体数据:")
    print(f"   诗歌总数: {len(poems)}")
    print(f"   诗人总数: {len(poets)}")

    # 朝代统计
    dynasty_counter = Counter(p.get('dynasty', '未知') for p in poems)
    print(f"\n📈 朝代分布:")
    max_count = max(dynasty_counter.values()) if dynasty_counter else 1
    for dynasty, count in sorted(dynasty_counter.items(), key=lambda x: -x[1]):
        bar = print_bar(count, max_count)
        print(f"   {dynasty:6s} {bar} {count}")

    # 作者统计（前10）
    author_counter = Counter(p.get('author', '佚名') for p in poems)
    print(f"\n👤 作品最多的诗人 (Top 10):")
    max_count = max(count for _, count in author_counter.most_common(10))
    for author, count in author_counter.most_common(10):
        bar = print_bar(count, max_count)
        print(f"   {author:8s} {bar} {count}")

    # 类型统计
    type_counter = Counter(p.get('type', '未知') for p in poems)
    print(f"\n📝 作品类型:")
    for t, count in sorted(type_counter.items(), key=lambda x: -x[1]):
        print(f"   {t}: {count}")

    # 体裁统计（前10）
    style_counter = Counter(p.get('style', '未知') for p in poems)
    print(f"\n🏷️  体裁分布 (Top 10):")
    for style, count in style_counter.most_common(10):
        print(f"   {style}: {count}")

    # 标签统计（前15）
    tag_counter = Counter()
    for poem in poems:
        for tag in poem.get('tags', []):
            tag_counter[tag] += 1
    print(f"\n🏷️  热门标签 (Top 15):")
    for tag, count in tag_counter.most_common(15):
        print(f"   {tag}: {count}")

    print("\n" + "=" * 60)


def print_author_stats(poems: List[Dict]):
    """打印作者统计"""
    print("\n" + "=" * 60)
    print("           按作者统计")
    print("=" * 60 + "\n")

    author_counter = Counter(p.get('author', '佚名') for p in poems)
    author_dynasty = {}
    for poem in poems:
        author = poem.get('author', '佚名')
        dynasty = poem.get('dynasty', '未知')
        if author not in author_dynasty:
            author_dynasty[author] = dynasty

    print(f"{'作者':<10} {'朝代':<6} {'作品数':<8}")
    print("-" * 30)
    for author, count in author_counter.most_common(20):
        dynasty = author_dynasty.get(author, '未知')
        print(f"{author:<10} {dynasty:<6} {count:<8}")

    print(f"\n总计: {len(author_counter)} 位诗人")
    print("=" * 60 + "\n")


def print_dynasty_stats(poems: List[Dict]):
    """打印朝代统计"""
    print("\n" + "=" * 60)
    print("           按朝代统计")
    print("=" * 60 + "\n")

    dynasty_counter = Counter(p.get('dynasty', '未知') for p in poems)
    total = len(poems)

    print(f"{'朝代':<8} {'作品数':<8} {'占比'}")
    print("-" * 30)
    for dynasty, count in sorted(dynasty_counter.items(), key=lambda x: -x[1]):
        percentage = count / total * 100 if total > 0 else 0
        print(f"{dynasty:<8} {count:<8} {percentage:.1f}%")

    print(f"\n总计: {total} 首诗歌")
    print("=" * 60 + "\n")


def print_type_stats(poems: List[Dict]):
    """打印类型统计"""
    print("\n" + "=" * 60)
    print("           按类型统计")
    print("=" * 60 + "\n")

    type_counter = Counter(p.get('type', '未知') for p in poems)
    total = len(poems)

    print(f"{'类型':<8} {'作品数':<8} {'占比'}")
    print("-" * 30)
    for t, count in sorted(type_counter.items(), key=lambda x: -x[1]):
        percentage = count / total * 100 if total > 0 else 0
        print(f"{t:<8} {count:<8} {percentage:.1f}%")

    print(f"\n总计: {total} 首诗歌")
    print("=" * 60 + "\n")


def print_style_stats(poems: List[Dict]):
    """打印体裁统计"""
    print("\n" + "=" * 60)
    print("           按体裁统计")
    print("=" * 60 + "\n")

    style_counter = Counter(p.get('style', '未知') for p in poems)
    total = len(poems)

    print(f"{'体裁':<20} {'作品数':<8} {'占比'}")
    print("-" * 40)
    for style, count in style_counter.most_common(20):
        percentage = count / total * 100 if total > 0 else 0
        print(f"{style:<20} {count:<8} {percentage:.1f}%")

    print(f"\n总计: {total} 首诗歌")
    print("=" * 60 + "\n")


def main():
    parser = argparse.ArgumentParser(
        description='Chinese Poetry DB - 统计分析工具',
        formatter_class=argparse.RawDescriptionHelpFormatter
    )

    parser.add_argument('--author', '-a', action='store_true', help='按作者统计')
    parser.add_argument('--dynasty', '-d', action='store_true', help='按朝代统计')
    parser.add_argument('--type', '-t', action='store_true', help='按类型统计')
    parser.add_argument('--style', '-s', action='store_true', help='按体裁统计')

    args = parser.parse_args()

    # 加载数据
    poems = load_data('poetry_sample.json')
    poets = load_data('poets.json')

    if not poems:
        sys.exit(1)

    # 根据参数选择输出
    if args.author:
        print_author_stats(poems)
    elif args.dynasty:
        print_dynasty_stats(poems)
    elif args.type:
        print_type_stats(poems)
    elif args.style:
        print_style_stats(poems)
    else:
        print_overall_stats(poems, poets)


if __name__ == '__main__':
    main()