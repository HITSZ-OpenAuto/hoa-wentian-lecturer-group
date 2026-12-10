import matplotlib.pyplot as plt

plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False

# 方波关键点
x = [0, 3, 3, 6]
y = [6e-3, 6e-3, -12e-3, -12e-3]

fig, ax = plt.subplots(figsize=(9, 5))
ax.plot(x, y, color="#222222", linewidth=2.2)

# 坐标轴
ax.spines['left'].set_position('zero')
ax.spines['bottom'].set_position('zero')
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)

# 坐标轴箭头
ax.plot(1, 0, ">k", transform=ax.get_yaxis_transform(), clip_on=False)
ax.plot(0, 1, "^k", transform=ax.get_xaxis_transform(), clip_on=False)

# 标注电平
ax.text(-0.45, 6.3e-3, r'$6\times 10^{-3}$', fontsize=12)
ax.text(-0.65, -12.8e-3, r'$-12\times 10^{-3}$', fontsize=12)

ax.set_xlim(-1.2, 7.2)
ax.set_ylim(-14.5e-3, 8.5e-3)
ax.set_xticks([])
ax.set_yticks([])

plt.tight_layout()
plt.show()
