import json
from datetime import date
from utils.seedream import generate_poster
from utils.prompt_generator import gen_one_prompt
from utils.file_storage import save_poster, save_poster_info

def test_single_poster():
    print("=== 测试生成单张城市文旅海报 ===")
    
    try:
        # 生成提示词
        prompt_info = gen_one_prompt()
        print(f"城市: {prompt_info['city']}")
        print(f"风格: {prompt_info['style']}")
        print(f"提示词: {prompt_info['prompt']}")
        
        # 调用API生成图片
        print("\n正在调用火山引擎Seedream API...")
        img_url = generate_poster(prompt_info["prompt"])
        print(f"图片URL: {img_url}")
        
        # 保存图片到本地
        print("\n正在保存图片...")
        local_path = save_poster(img_url)
        print(f"本地路径: {local_path}")
        
        # 保存海报信息
        poster_data = {
            "city": prompt_info["city"],
            "style": prompt_info["style"],
            "prompt": prompt_info["prompt"],
            "image_url": img_url,
            "local_path": local_path,
            "date": date.today().strftime("%Y-%m-%d")
        }
        info_path = save_poster_info(poster_data)
        print(f"信息文件: {info_path}")
        
        print("\n=== 测试完成 ===")
        print(json.dumps(poster_data, ensure_ascii=False, indent=2))
        
    except Exception as e:
        print(f"测试失败: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_single_poster()