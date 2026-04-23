from fastmcp import FastMCP
import json
from datetime import date
from utils.seedream import generate_poster
from utils.prompt_generator import gen_one_prompt, gen_batch, CITY_LANDMARKS
from utils.file_storage import save_poster, save_poster_info, get_saved_posters

mcp = FastMCP("每日城市文旅画")

@mcp.tool("生成今日城市文旅画（批量）")
def generate_city_paint(count: int = 10) -> str:
    try:
        data = []
        prompts = gen_batch(min(count, 20))
        for prompt_info in prompts:
            img_url = generate_poster(prompt_info["prompt"])
            local_path = save_poster(img_url)
            poster_data = {
                "id": prompt_info["id"],
                "city": prompt_info["city"],
                "style": prompt_info["style"],
                "prompt": prompt_info["prompt"],
                "image_url": img_url,
                "local_path": local_path,
                "date": date.today().strftime("%Y-%m-%d")
            }
            save_poster_info(poster_data)
            data.append(poster_data)
        return json.dumps(data, ensure_ascii=False, indent=2)
    except Exception as e:
        return f"生成失败：{str(e)}"

@mcp.tool("生成指定城市多风格画")
def generate_city_specify(city: str, count: int = 5) -> str:
    if city not in CITY_LANDMARKS:
        return f"不支持：{city}，可选：{', '.join(CITY_LANDMARKS.keys())}"
    
    import random
    from utils.prompt_generator import STYLES, ATMOSPHERES
    
    res = []
    used_style = set()
    for _ in range(min(count, 10)):
        style = random.choice(STYLES)
        while style in used_style:
            style = random.choice(STYLES)
        used_style.add(style)
        atmosphere = random.choice(ATMOSPHERES)
        landmarks = random.sample(CITY_LANDMARKS[city], 3)
        prompt = f"{style}, {city}全景, {', '.join(landmarks)}, {atmosphere}, 无人物, 超清"
        img_url = generate_poster(prompt)
        local_path = save_poster(img_url)
        poster_data = {
            "city": city, 
            "style": style, 
            "prompt": prompt, 
            "image_url": img_url,
            "local_path": local_path,
            "date": date.today().strftime("%Y-%m-%d")
        }
        save_poster_info(poster_data)
        res.append(poster_data)
    return json.dumps(res, ensure_ascii=False, indent=2)

@mcp.tool("获取今日已保存海报")
def get_today_posters() -> str:
    try:
        posters = get_saved_posters()
        return json.dumps(posters, ensure_ascii=False, indent=2)
    except Exception as e:
        return f"获取失败：{str(e)}"

@mcp.tool("生成单张海报测试")
def generate_single_test() -> str:
    try:
        prompt_info = gen_one_prompt()
        img_url = generate_poster(prompt_info["prompt"])
        local_path = save_poster(img_url)
        poster_data = {
            "city": prompt_info["city"],
            "style": prompt_info["style"],
            "prompt": prompt_info["prompt"],
            "image_url": img_url,
            "local_path": local_path,
            "date": date.today().strftime("%Y-%m-%d")
        }
        save_poster_info(poster_data)
        return json.dumps(poster_data, ensure_ascii=False, indent=2)
    except Exception as e:
        return f"生成失败：{str(e)}"

if __name__ == "__main__":
    mcp.run()