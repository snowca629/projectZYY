# app.py
from flask import Flask, request, jsonify  # Flask 核心模块，请求处理和JSON响应
from flask_cors import CORS  # 跨域资源共享支持
import io, base64  # 内存流操作和base64编解码
from PIL import Image  # 图像处理库
import torch  # PyTorch深度学习框架
from torchvision import transforms  # 图像预处理变换
import torch.nn.functional as F  # 神经网络函数库（如softmax）
import pymysql  # MySQL数据库连接

# ================== Flask 应用初始化配置 ==================
app = Flask(__name__)  # 创建Flask应用实例
CORS(app)  # 启用CORS，允许前端跨域访问API

# ================== 模型加载和配置部分 ==================
MODEL_PATH = "model.pt"  # 训练好的PyTorch模型文件路径
LABELS_PATH = "labels.txt"  # 标签文件路径，包含所有可识别类别

# 读取标签文件，构建标签列表
try:
    with open(LABELS_PATH, "r", encoding="utf-8") as f:
        # 逐行读取，去除空白行和每行的首尾空格
        labels = [l.strip() for l in f if l.strip()]
    print(f"✅ 成功加载标签文件，共 {len(labels)} 个类别")
except Exception as e:
    print(f"❌ 标签文件加载失败: {e}")
    raise

# 加载TorchScript模型（优化后的模型格式）
try:
    model = torch.jit.load(MODEL_PATH, map_location="cpu")  # 加载到CPU上
    model.eval()  # 设置为评估模式（关闭dropout等训练专用层）
    print("✅ TorchScript模型加载成功")
except Exception as e:
    print(f"❌ 模型加载失败: {e}")
    raise

# 图像预处理流水线（必须与模型训练时的预处理保持一致）
transform = transforms.Compose([
    transforms.Resize(256),  # 调整图像大小，短边为256像素
    transforms.CenterCrop(224),  # 中心裁剪为224x224（常见输入尺寸）
    transforms.ToTensor(),  # 转换为Tensor格式（0-1范围）
    # 图像标准化（使用ImageNet数据集的均值和标准差）
    transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225]),
])


# ================== 路由定义部分 ==================

@app.route("/", methods=["GET"])
def index():
    """根路径接口，用于测试API是否正常运行"""
    return jsonify({"message": "PyTorch Herb Recognition API is running."})


@app.route("/predict", methods=["POST"])
def predict():
    """
    图像识别预测接口
    支持两种上传方式：
    1. 表单文件上传（multipart/form-data）
    2. Base64编码字符串（application/json）
    """
    img = None  # 初始化图像变量

    # 1. 检查是否为表单文件上传（前端使用FormData）
    if "file" in request.files:
        file = request.files["file"]
        # 通过文件流读取图像，确保转换为RGB格式（避免PNG的RGBA问题）
        img = Image.open(file.stream).convert("RGB")
        print("📁 接收到文件上传")

    # 2. 如果不是文件上传，检查JSON数据中的base64图像
    else:
        data = request.get_json(silent=True)  # silent=True表示解析失败返回None
        if data and "image" in data:
            try:
                # 解码base64字符串（去除可能的data:image前缀）
                img_data = base64.b64decode(data["image"].split(",")[-1] if "," in data["image"] else data["image"])
                # 将字节数据转换为图像对象
                img = Image.open(io.BytesIO(img_data)).convert("RGB")
                print("🔤 接收到Base64图像")
            except Exception as e:
                return jsonify({"error": "Base64解码错误", "detail": str(e)}), 400
        else:
            return jsonify({"error": "请求中未包含图像数据"}), 400

    # 如果两种方式都未获取到图像，返回错误
    if img is None:
        return jsonify({"error": "未提供有效图像"}), 400

    # ========== 模型推理部分 ==========
    try:
        # 图像预处理：应用变换并添加批次维度（batch_size=1）
        input_tensor = transform(img).unsqueeze(0)

        # 推理阶段（不计算梯度，提升性能）
        with torch.no_grad():
            output = model(input_tensor)

            # 处理多输出模型（某些模型可能返回元组）
            if isinstance(output, tuple):
                output = output[0]  # 通常第一个元素是主输出

            # 将logits转换为概率分布（所有类别概率和为1）
            probabilities = F.softmax(output, dim=1)

            # 获取Top-K个最高概率结果（k取3和类别数的最小值）
            topk_results = torch.topk(probabilities, k=min(3, probabilities.shape[1]))
            top_indices = topk_results.indices[0].cpu().tolist()  # 类别索引列表
            top_confidences = topk_results.values[0].cpu().tolist()  # 置信度列表

        # ========== 数据库查询部分 ==========
        results = []
        for i, class_index in enumerate(top_indices):
            # 根据索引获取标签名，确保不越界
            label_name = labels[class_index] if class_index < len(labels) else f"未知类别_{class_index}"

            # 查询数据库获取草药编号
            conn = get_db_connection()
            cursor = conn.cursor()
            # 同时匹配标签名和草药名（提高查询灵活性）
            cursor.execute(
                "SELECT herb_num FROM herbs WHERE herb_label = %s OR herb_name = %s LIMIT 1",
                (label_name, label_name)
            )
            herb_record = cursor.fetchone()
            cursor.close()
            conn.close()

            # 构建单个预测结果
            result = {
                "label": label_name,
                "confidence": float(top_confidences[i]),  # 转换为Python float类型
                "herb_num": herb_record["herb_num"] if herb_record else None
            }
            results.append(result)
            print(f"🔍 预测结果 {i + 1}: {label_name} (置信度: {top_confidences[i]:.3f})")

        return jsonify({"predictions": results})

    except Exception as e:
        print(f"❌ 预测过程中出错: {e}")
        return jsonify({"error": "模型推理失败", "details": str(e)}), 500


# ================== 数据库相关接口 ==================

def get_db_connection():
    """
    创建并返回数据库连接对象
    使用DictCursor使返回结果为字典格式（字段名作为键）
    """
    return pymysql.connect(
        host="127.0.0.1",  # 数据库服务器地址（本地）
        user="root",  # 数据库用户名
        password="222222",  # 数据库密码
        database="herbdb",  # 数据库名称
        charset="utf8mb4",  # 字符集（支持中文和表情符号）
        cursorclass=pymysql.cursors.DictCursor  # 返回字典形式的结果
    )


@app.route("/herbs", methods=["GET"])
def get_all_herbs():
    """获取所有草药的基本信息列表（编号和名称）"""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT herb_num, herb_name FROM herbs")  # 只查询必要字段
        herbs_list = cursor.fetchall()  # 获取所有记录
        cursor.close()
        conn.close()
        return jsonify(herbs_list)  # 直接返回查询结果
    except Exception as e:
        print(f"❌ 获取草药列表失败: {e}")
        return jsonify({"error": "服务器内部错误", "details": str(e)}), 500


@app.route("/herb/<int:herb_id>", methods=["GET"])
def get_herb_detail(herb_id):
    """根据草药编号获取详细信息"""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM herbs WHERE herb_num = %s", (herb_id,))
        herb_detail = cursor.fetchone()  # 获取单条记录
        cursor.close()
        conn.close()

        if herb_detail:
            return jsonify(herb_detail)
        else:
            return jsonify({"error": "未找到该草药"}), 404
    except Exception as e:
        print(f"❌ 查询草药详情失败: {e}")
        return jsonify({"error": "服务器内部错误", "details": str(e)}), 500


@app.route("/search", methods=["GET"])
def search_herb():
    """根据关键词搜索草药（名称或标签）"""
    keyword = request.args.get("q", "").strip()  # 获取URL查询参数
    if not keyword:
        return jsonify({"error": "请输入搜索内容"}), 400

    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        # 使用LIKE进行模糊匹配，%表示任意字符
        sql = """
            SELECT * FROM herbs 
            WHERE herb_name LIKE %s OR herb_label LIKE %s
            LIMIT 1  # 只返回最先匹配的一条记录
        """
        cursor.execute(sql, (f"%{keyword}%", f"%{keyword}%"))
        herb_result = cursor.fetchone()
        cursor.close()
        conn.close()

        if herb_result:
            return jsonify({"herb": herb_result})
        else:
            return jsonify({"error": "目前暂未收录该中草药"}), 404
    except Exception as e:
        print(f"❌ 搜索草药失败: {e}")
        return jsonify({"error": "服务器内部错误", "details": str(e)}), 500


# ================== 应用启动入口 ==================
if __name__ == "__main__":
    # 启动Flask开发服务器
    # host="0.0.0.0" 允许外部访问，port=5000 指定端口，debug=True 开启调试模式
    app.run(host="0.0.0.0", port=5000, debug=True)