import json
import pandas as pd

# 1️⃣ 读取 TopoJSON 文件
with open("Ambulance_Stations.json", "r", encoding="utf-8") as f:
    topo = json.load(f)

# 2️⃣ 获取对象名称（一般是 'Ambulance_Stations'）
object_name = list(topo["objects"].keys())[0]

# 3️⃣ 提取 geometries
features = topo["objects"][object_name]["geometries"]

# 4️⃣ 提取并格式化州名
states = []
for feature in features:
    props = feature.get("properties", {})
    state = props.get("facility_state")
    if state:
        # 转为首字母大写、其余小写
        formatted_state = state.capitalize()
        states.append(formatted_state)

# 5️⃣ 统计数量
df = pd.DataFrame(states, columns=["facility_state"])
count_by_state = df.value_counts().reset_index(name="Hospitals")

# 6️⃣ 排序并保存
count_by_state = count_by_state.sort_values(by="Hospitals", ascending=False).reset_index(drop=True)
count_by_state.to_csv("hospital_count_by_state.csv", index=False)

print("✅ 已生成 hospital_count_by_state.csv：")
print(count_by_state)
