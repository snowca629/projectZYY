import torch
import torchvision.models as models
import os

# 和训练时保持一致
num_classes = 24
model = models.resnet18(weights=None)
model.fc = torch.nn.Linear(model.fc.in_features, num_classes)

# 加载训练好的权重
model.load_state_dict(torch.load("best.pth", map_location="cpu"))
model.eval()

# 生成 TorchScript 模型
example_input = torch.randn(1, 3, 224, 224)
traced_script_module = torch.jit.trace(model, example_input)
traced_script_module.save("model.pt")

# ===== 自动生成 labels.txt =====
# 这里用训练集文件夹名作为类别标签
train_dir = os.path.join("data", "train")

class_names = sorted(os.listdir(train_dir))  # 按字母排序，保持和训练时一致

with open("labels.txt", "w", encoding="utf-8") as f:
    for name in class_names:
        f.write(name + "\n")

print("✅ 模型已导出为 TorchScript 格式：model.pt")
print("✅ 已生成 labels.txt（包含真实的中草药名称）")
