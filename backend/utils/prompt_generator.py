import random
import json
from datetime import date
from typing import List, Dict, Any

CITY_LANDMARKS: Dict[str, List[str]] = {
    "洛阳": ["应天门", "明堂", "天堂", "洛河", "龙门石窟远景", "牡丹花海"],
    "西安": ["大雁塔", "大唐不夜城", "明城墙", "钟鼓楼", "芙蓉园"],
    "苏州": ["平江路", "拙政园", "周庄", "乌篷船", "江南石桥"],
    "重庆": ["洪崖洞", "长江索道", "两江交汇", "山城梯道", "吊脚楼"],
    "杭州": ["西湖", "断桥", "雷峰塔", "苏堤", "龙井茶园"],
    "南京": ["秦淮河", "夫子庙", "梧桐大道", "明城墙", "中山陵"],
    "成都": ["宽窄巷子", "锦里", "熊猫基地", "武侯祠"],
    "青岛": ["栈桥", "八大关", "五四广场", "德式建筑", "碧海"],
    "大理": ["洱海", "苍山", "古城门", "白族民居", "樱花"],
    "厦门": ["鼓浪屿", "环岛路", "双子塔", "闽南古厝"],
    "武汉": ["黄鹤楼", "长江大桥", "樱花大道", "东湖"],
    "长沙": ["橘子洲头", "岳麓山", "火宫殿"],
    "广州": ["广州塔", "陈家祠", "骑楼街", "珠江"],
    "沈阳": ["沈阳故宫", "张氏帅府", "中街"],
    "乌鲁木齐": ["大巴扎", "天山", "草原毡房"],
}

STYLES: List[str] = [
    "电影级宽幅摄影, 8K超清, 胶片质感",
    "国风全景插画, 水墨意境, 工笔重彩",
    "新海诚动漫风, 明亮光影, 治愈色彩",
    "赛博朋克, 霓虹雨夜, 未来科技感",
    "古典油画, 笔触肌理, 印象派光影",
    "极简治愈, 莫兰迪色系, 扁平插画",
    "宫崎骏童话风, 梦幻柔和",
    "复古港风, 暖黄胶片, 怀旧夜景",
    "未来科幻, 全息光影, 星际都市",
    "水墨山水, 留白意境, 东方古韵",
]

ATMOSPHERES: List[str] = [
    "春日薄雾, 清晨柔光",
    "黄昏暮色, 晚霞漫天",
    "深夜霓虹, 万家灯火",
    "晴空万里, 阳光明媚",
    "烟雨朦胧, 江南细雨",
    "冬日初雪, 银装素裹",
    "秋日金黄, 落叶纷飞",
    "丁达尔光, 逆光剪影",
    "宁静治愈, 空镜头",
    "人间烟火, 热闹市井",
]

def gen_one_prompt() -> Dict[str, Any]:
    """生成一个随机的城市文旅海报提示词，每次调用都生成不同主题"""
    # 随机选择城市
    city = random.choice(list(CITY_LANDMARKS.keys()))
    
    # 随机选择风格
    style = random.choice(STYLES)
    
    # 随机选择氛围
    atmosphere = random.choice(ATMOSPHERES)
    
    # 随机选择3个地标
    landmarks = random.sample(CITY_LANDMARKS[city], k=3)
    
    # 生成完整提示词
    prompt = (
        f"{style}, {city}全景, {', '.join(landmarks)}, {atmosphere}, "
        f"无人物, 超清细节, 构图稳定, 文旅海报"
    )
    
    return {"city": city, "style": style, "prompt": prompt}

def gen_batch(count: int = 10) -> List[Dict[str, Any]]:
    results = []
    for _ in range(count):
        info = gen_one_prompt()
        results.append({
            "id": len(results) + 1,
            "city": info["city"],
            "style": info["style"],
            "prompt": info["prompt"]
        })
    return results