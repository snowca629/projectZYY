# app.py
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import io, base64
from PIL import Image
import torch
from torchvision import transforms
import torch.nn.functional as F
import pymysql
import os
import traceback

# ================== Flask 应用初始化配置 ==================
app = Flask(__name__)
CORS(app)

# 设置静态资源目录以便小程序访问图片
STATIC_URL = "http://127.0.0.1:5000/static/"

@app.route('/static/<path:filename>')
def serve_static(filename):
    return send_from_directory('static', filename)

# ================== 模型加载 ==================
MODEL_PATH = os.environ.get("MODEL_PATH", "model.pt")
LABELS_PATH = os.environ.get("LABELS_PATH", "labels.txt")

try:
    with open(LABELS_PATH, "r", encoding="utf-8") as f:
        labels = [l.strip() for l in f if l.strip()]
except Exception as e:
    print(f"❌ 标签文件加载失败: {e}")
    raise

try:
    model = torch.jit.load(MODEL_PATH, map_location="cpu")
    model.eval()
except Exception as e:
    print(f"❌ 模型加载失败: {e}")
    raise

transform = transforms.Compose([
    transforms.Resize(256),
    transforms.CenterCrop(224),
    transforms.ToTensor(),
    transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225]),
])

# ================== 数据库相关 ==================
def get_db_connection():
    return pymysql.connect(
        host=os.environ.get("DB_HOST", "127.0.0.1"),
        user=os.environ.get("DB_USER", "root"),
        password=os.environ.get("DB_PASSWORD", "123456"),
        database=os.environ.get("DB_NAME", "herbdb"),
        charset="utf8mb4",
        cursorclass=pymysql.cursors.DictCursor,
        autocommit=True,
    )

def format_herb_img(img_path):
    """补全图片URL"""
    if not img_path: return None
    if img_path.startswith("http"): return img_path
    # 去除路径前缀中的 static/
    clean_path = img_path.replace("static/", "")
    return STATIC_URL + clean_path

@app.route("/predict", methods=["POST"])
def predict():
    img = None
    if "file" in request.files:
        file = request.files["file"]
        img = Image.open(file.stream).convert("RGB")
    else:
        data = request.get_json(silent=True)
        if data and "image" in data:
            raw = data["image"]
            b64 = raw.split(",")[-1] if isinstance(raw, str) and "," in raw else raw
            img = Image.open(io.BytesIO(base64.b64decode(b64))).convert("RGB")

    if not img: return jsonify({"error": "无图像"}), 400

    try:
        input_tensor = transform(img).unsqueeze(0)
        with torch.no_grad():
            output = model(input_tensor)
            probabilities = F.softmax(output if not isinstance(output, tuple) else output[0], dim=1)
            topk = torch.topk(probabilities, k=min(3, probabilities.shape[1]))
            top_indices = topk.indices[0].cpu().tolist()
            top_confidences = topk.values[0].cpu().tolist()
    except Exception as e:
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500

    results = []
    conn = None
    cursor = None
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        for i, class_index in enumerate(top_indices):
            label_name = labels[class_index]
            herb_info = {
                "label": label_name, 
                "confidence": float(top_confidences[i]), 
                "herb_num": None, 
                "official_img": None
            }
            cursor.execute("SELECT * FROM herbs WHERE herb_label = %s OR herb_name = %s LIMIT 1", (label_name, label_name))
            record = cursor.fetchone()
            if record:
                herb_info["herb_num"] = record.get("herb_num")
                for k in ["herb_img", "img", "image", "pic", "herb_pic"]:
                    if record.get(k):
                        herb_info["official_img"] = format_herb_img(record[k])
                        break
            results.append(herb_info)
        return jsonify({"predictions": results})
    except:
        return jsonify({"predictions": []})
    finally:
        if cursor: cursor.close()
        if conn: conn.close()

@app.route("/herbs", methods=["GET"])
def get_all_herbs():
    conn = None
    cursor = None
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM herbs")
        herbs = cursor.fetchall()
        # 补全图片URL
        for herb in herbs:
            for k in ["herb_img", "img", "image", "pic", "herb_pic"]:
                if herb.get(k):
                    herb["herb_img"] = format_herb_img(herb[k])
                    break
        return jsonify(herbs)
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        if cursor: cursor.close()
        if conn: conn.close()

@app.route("/herb/<int:herb_id>", methods=["GET"])
def get_herb_detail(herb_id):
    conn = None
    cursor = None
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM herbs WHERE herb_num = %s", (herb_id,))
        herb = cursor.fetchone()
        if herb:
            for k in ["herb_img", "img", "image", "pic", "herb_pic"]:
                if herb.get(k):
                    herb["herb_img"] = format_herb_img(herb[k])
                    break
            return jsonify(herb)
        return jsonify({"error": "未找到"}), 404
    finally:
        if cursor: cursor.close()
        if conn: conn.close()

@app.route("/search", methods=["GET"])
def search_herb():
    keyword = request.args.get("q", "").strip()
    if not keyword: return jsonify({"error": "请输入搜索内容"}), 400
    conn = None
    cursor = None
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        print(f"🔎 正在搜索: {keyword}")
        cursor.execute("SELECT * FROM herbs WHERE herb_name LIKE %s OR herb_label LIKE %s", (f"%{keyword}%", f"%{keyword}%"))
        herbs = cursor.fetchall()
        # 补全图片URL
        for herb in herbs:
            for k in ["herb_img", "img", "image", "pic", "herb_pic"]:
                if herb.get(k):
                    herb["herb_img"] = format_herb_img(herb[k])
                    break
        return jsonify({"list": herbs}) if herbs else (jsonify({"error": "未收录"}), 404)
    except Exception as e:
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500
    finally:
        if cursor: cursor.close()
        if conn: conn.close()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
