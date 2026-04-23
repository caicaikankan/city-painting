import os
import requests
import json
from datetime import date, datetime

BASE_DIR = os.path.join(os.path.dirname(__file__), '..', 'data')
POSTERS_DIR = os.path.join(BASE_DIR, 'posters')
os.makedirs(POSTERS_DIR, exist_ok=True)

def save_poster(image_url, date_str=None):
    if date_str is None:
        date_str = date.today().strftime('%Y-%m-%d')
    
    timestamp = datetime.now().strftime('%H%M%S')
    filename = f"{date_str}_{timestamp}.jpg"
    local_path = os.path.join(POSTERS_DIR, filename)
    
    try:
        response = requests.get(image_url, timeout=30)
        response.raise_for_status()
        
        with open(local_path, 'wb') as f:
            f.write(response.content)
        
        print(f"海报已保存到: {local_path}")
        return local_path
        
    except Exception as e:
        print(f"保存海报失败: {e}")
        return None

def save_poster_info(poster_data, date_str=None):
    if date_str is None:
        date_str = date.today().strftime('%Y-%m-%d')
    
    timestamp = datetime.now().strftime('%H%M%S')
    filename = f"{date_str}_{timestamp}_info.json"
    local_path = os.path.join(POSTERS_DIR, filename)
    
    data = {
        "id": poster_data.get('id'),
        "date": poster_data.get('date', date_str),
        "city": poster_data.get('city'),
        "style": poster_data.get('style'),
        "image_url": poster_data.get('image_url'),
        "prompt": poster_data.get('prompt'),
        "local_path": poster_data.get('local_path'),
        "created_at": datetime.now().isoformat()
    }
    
    try:
        with open(local_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        
        print(f"海报信息已保存到: {local_path}")
        return local_path
        
    except Exception as e:
        print(f"保存海报信息失败: {e}")
        return None

def get_saved_posters(date_str=None):
    if date_str is None:
        date_str = date.today().strftime('%Y-%m-%d')
    
    files = []
    for filename in os.listdir(POSTERS_DIR):
        if filename.startswith(date_str) and filename.endswith('.jpg'):
            info_filename = filename.replace('.jpg', '_info.json')
            info_path = os.path.join(POSTERS_DIR, info_filename)
            info = {}
            if os.path.exists(info_path):
                with open(info_path, 'r', encoding='utf-8') as f:
                    info = json.load(f)
            
            files.append({
                "filename": filename,
                "path": os.path.join(POSTERS_DIR, filename),
                "size": os.path.getsize(os.path.join(POSTERS_DIR, filename)),
                "info": info
            })
    
    return sorted(files, key=lambda x: x['filename'], reverse=True)