import pandas as pd
import matplotlib.pyplot as plt

# サンプル用のデータを作成
data = {
    "month": ["Jan", "Feb", "Mar", "Apr", "May"],
    "sales": [10, 15, 20, 18, 22]
}

df = pd.DataFrame(data)

# グラフを描画
plt.plot(df["month"], df["sales"], marker="o")
plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.grid(True)

# 画像として保存
plt.savefig("sales_graph.png")

print("グラフを sales_graph.png として保存しました。")
