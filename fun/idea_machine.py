#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""视频创意灵感机：随机拼一个短视频点子。运行：python3 idea_machine.py"""

import random

SUBJECTS = ["一只橘猫", "穿汉服的女孩", "老式绿皮火车", "会发光的水母",
            "机器人管家", "街头卖糖葫芦的爷爷", "云朵上的小房子", "深夜便利店店员"]
SCENES = ["雨后的青石板巷子", "雪山脚下的湖边", "霓虹闪烁的夜市", "夏日蝉鸣的校园林荫道",
          "海边灯塔下", "云端之上", "老式照相馆里", "竹林深处"]
MOODS = ["治愈", "怀旧", "热血", "神秘", "搞笑", "浪漫", "孤独但温暖"]
SHOTS = ["一镜到底缓慢推进", "FPV 穿越机贴地飞行", "固定机位延时摄影",
         "跟拍特写", "俯瞰拉升全景", "第一人称 POV"]
COLORS = ["樱花粉", "雾霾蓝", "奶油黄", "薄荷绿", "落日橙", "葡萄紫", "珍珠白"]

def main():
    s, sc, m, sh = (random.choice(x) for x in (SUBJECTS, SCENES, MOODS, SHOTS))
    print("🎬 今日视频灵感")
    print(f"   主体：{s}")
    print(f"   场景：{sc}")
    print(f"   情绪：{m}")
    print(f"   镜头：{sh}")
    print(f"   幸运色：{random.choice(COLORS)}")
    print()
    print(f"💡 一句话创意：{s}出现在{sc}，{sh}，整体氛围{m}。")
    print(f"📝 提示词参考：{sc}，{s}缓缓入画，{sh}，光线柔和，{m}氛围，9:16 竖屏，10 秒。")

if __name__ == "__main__":
    main()
