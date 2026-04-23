import requests
import time
from config import SEEDREAM_API_KEY, SEEDREAM_MODEL, SEEDREAM_SIZE, SEEDREAM_ENDPOINT_URL

def generate_poster(prompt):
    try:
        url = f"{SEEDREAM_ENDPOINT_URL}/images/generations"
        headers = {
            "Authorization": f"Bearer {SEEDREAM_API_KEY}",
            "Content-Type": "application/json"
        }
        
        payload = {
            "model": SEEDREAM_MODEL,
            "prompt": prompt,
            "response_format": "url",
            "size": SEEDREAM_SIZE,
            "watermark": False,
            "stream": False
        }
        
        print(f"请求URL: {url}")
        print(f"请求头: {headers}")
        print(f"请求体: {payload}")
        
        max_retries = 3
        for i in range(max_retries):
            try:
                response = requests.post(url, headers=headers, json=payload, timeout=60)
                response.raise_for_status()
                
                result = response.json()
                if "data" in result and len(result["data"]) > 0:
                    image_url = result["data"][0]["url"]
                    return image_url
                elif "error" in result:
                    raise Exception(f"API错误: {result['error'].get('message', '未知错误')}")
                else:
                    raise Exception("API返回格式错误")
                    
            except Exception as e:
                print(f"第{i+1}次调用失败: {e}")
                if response:
                    print(f"  响应状态码: {response.status_code}")
                    try:
                        print(f"  响应内容: {response.text}")
                    except:
                        pass
                if i < max_retries - 1:
                    time.sleep(3)
                    continue
                else:
                    raise
        
    except Exception as e:
        print(f"生成海报失败: {e}")
        return "https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=city%20travel%20poster%20cinematic%20style&image_size=portrait_16_9"