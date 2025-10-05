import os
import numpy as np
import matplotlib.pyplot as plt

def mohr_circle(x_center, radius, stress_x, stress_y, stress_xy):
    # 创建图形
    plt.rcParams['font.family'] = 'Times New Roman'
    plt.rcParams['font.weight'] = 'bold'
    plt.rcParams['font.size'] = 18
    plt.figure(figsize=(12,12))
    ax = plt.subplot()
    
    # 图框线条
    for spine in ax.spines.values():
        spine.set_linewidth(2)

    # 创建圆的点
    theta = np.linspace(0, 2*np.pi, 100)
    x = x_center + radius * np.cos(theta)
    y = 0 + radius * np.sin(theta)
    # 绘制圆
    ax.plot(x, y, linewidth=2)

    # 标记四个顶点并标注坐标
    top = (x_center, radius)
    bottom = (x_center, -radius)
    left = (x_center - radius, 0)
    right = (x_center + radius, 0)
    x = (stress_x, stress_xy)
    y = (stress_y, -stress_xy)
    

    # 绘制标记点
    ax.scatter([top[0], bottom[0], left[0], right[0], x[0], y[0]],
               [top[1], bottom[1], left[1], right[1], x[1], y[1]],
               color='red', s=40)

    # 绘制连接左右顶点的黑色虚线
    ax.plot([left[0], right[0]], [left[1], right[1]], 
            color='black', linestyle='--', linewidth=1)
            
    # 绘制连接上下顶点的黑色虚线
    ax.plot([top[0], bottom[0]], [top[1], bottom[1]], 
            color='black', linestyle='--', linewidth=1)

    # 绘制连接标记点的黑色虚线
    ax.plot([x[0], y[0]], [x[1], y[1]],
            color='red', linestyle='-', linewidth=2)

    # 添加坐标标注
    ax.annotate(f'({top[0]:.3f}, {top[1]:.3f})', (top[0], top[1]), 
               textcoords="offset points", xytext=(45,3), ha='center', 
               fontsize=18, fontweight='bold')
    ax.annotate(f'({bottom[0]:.3f}, {bottom[1]:.3f})', (bottom[0], bottom[1]), 
               textcoords="offset points", xytext=(45,-9), ha='center',
               fontsize=18, fontweight='bold')
    ax.annotate(f'({left[0]:.3f}, {left[1]:.3f})', (left[0], left[1]), 
               textcoords="offset points", xytext=(0,10), ha='center',
               fontsize=18, fontweight='bold')
    ax.annotate(f'({right[0]:.3f}, {right[1]:.3f})', (right[0], right[1]), 
               textcoords="offset points", xytext=(0,10), ha='center',
               fontsize=18, fontweight='bold')
    ax.annotate(f'({x[0]:.3f}, {x[1]:.3f})', (x[0], x[1]),
               textcoords="offset points", xytext=(10,-15), ha='center',
               fontsize=18, fontweight='bold')
    ax.annotate(f'({y[0]:.3f}, {y[1]:.3f})', (y[0], y[1]),
               textcoords="offset points", xytext=(10,10), ha='center',
               fontsize=18, fontweight='bold')
               
    # 计算两点连线与x轴的夹角
    angle = np.degrees(np.arctan2(y[1]-x[1], y[0]-x[0]))
    # 标注角度
    if stress_xy <= 0:
        xytext=(20,15)
    else:
        xytext=(20,-15)

    ax.annotate(f'{angle:.1f}°', (x_center, 0),
               textcoords="offset points", xytext=xytext, ha='center',
               fontsize=14, fontweight='bold')


    # 设置坐标轴比例相等
    ax.set_aspect('equal')

    # 调整图形边距
    plt.subplots_adjust(left=0.1, right=0.9, bottom=0.1, top=0.9)

    # 添加标题和标签
    plt.title(f'Mohr Circle', fontweight='bold', fontsize=18)
    plt.xlabel('X-axis', fontweight='bold', fontsize=16)
    plt.ylabel('Y-axis', fontweight='bold', fontsize=16)

    # 保存图形
    if not os.path.exists('./output'):
        os.makedirs('./output')
    plt.savefig('./output/mohr_circle.png', dpi=600)

     # 显示图形
    plt.show()

if __name__ == "__main__":
    pass