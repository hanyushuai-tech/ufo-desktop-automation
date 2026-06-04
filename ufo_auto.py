# -*- coding: utf-8 -*-
"""
UFO 通用桌面自动化工具
用法: python ufo_auto.py "你的任务描述"
示例:
  python ufo_auto.py "打开记事本，输入 Hello World"
  python ufo_auto.py "在浏览器搜索 Python 教程"
  python ufo_auto.py "打开微信，给张三发送你好"
"""

import os
import sys
import asyncio

# 清除代理环境变量（解决 SOCKS 代理错误）
for key in ['HTTP_PROXY', 'HTTPS_PROXY', 'ALL_PROXY', 'http_proxy', 'https_proxy', 'all_proxy']:
    os.environ.pop(key, None)

# 设置工作目录
os.chdir(r'E:\ClaudeCode\UFO')

def main():
    if len(sys.argv) < 2:
        print("=" * 60)
        print("  UFO 通用桌面自动化工具")
        print("=" * 60)
        print()
        print("用法: python ufo_auto.py \"任务描述\"")
        print()
        print("示例:")
        print('  python ufo_auto.py "打开记事本，输入 Hello World"')
        print('  python ufo_auto.py "在浏览器搜索 Python 教程"')
        print('  python ufo_auto.py "打开微信，给张三发送你好"')
        print('  python ufo_auto.py "打开文件管理器，浏览 C 盘"')
        print()
        sys.exit(0)

    # 获取任务描述
    task = " ".join(sys.argv[1:])

    print("=" * 60)
    print(f"  任务: {task}")
    print("=" * 60)
    print()

    # 设置 UFO 参数
    sys.argv = ['ufo', '--request', task, '--log-level', 'INFO']

    # 导入并运行 UFO
    from ufo import ufo

    try:
        asyncio.run(ufo.main())
    except EOFError:
        # UFO 任务完成后进入交互模式，无输入时抛出 EOFError
        # 这表示任务已成功完成
        print()
        print("=" * 60)
        print("  ✅ 任务执行完成！")
        print("=" * 60)
        sys.exit(0)
    except KeyboardInterrupt:
        print()
        print("=" * 60)
        print("  ⚠️ 用户中断")
        print("=" * 60)
        sys.exit(1)
    except Exception as e:
        print()
        print("=" * 60)
        print(f"  ❌ 错误: {e}")
        print("=" * 60)
        sys.exit(1)

if __name__ == "__main__":
    main()
