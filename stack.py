# 简化版本 - 直接在代码中设置路径
import os
import cv2
import numpy as np
from pathlib import Path

def simple_star_trail_stack():
    # 设置路径
    input_folder = "input"
    output_folder = "output"
    
    # 获取所有图片文件
    folder = Path(input_folder)
    image_paths = list(folder.glob("*.jpg")) + list(folder.glob("*.JPG"))
    image_paths.sort()
    
    # 创建输出文件夹
    output_path = Path(output_folder)
    output_path.mkdir(parents=True, exist_ok=True)
    
    # 初始化堆栈
    current_stack = None
    
    for i, image_path in enumerate(image_paths):
        # 读取图片
        current_image = cv2.imread(str(image_path))
        
        if current_image is None:
            continue
            
        # 第一张图片直接作为初始堆栈
        if current_stack is None:
            current_stack = current_image.copy()
        else:
            # 优化算法：取当前堆栈与新图片的最大值
            current_stack = np.maximum(current_stack, current_image)
        
        # 保存堆栈结果
        output_filename = output_path / f"stack_{i+1:06d}.jpg"
        cv2.imwrite(str(output_filename), current_stack)
        
        if (i + 1) % 50 == 0:
            print(f"已处理 {i + 1} 张图片")
    
    print(f"完成！共生成 {len(image_paths)} 张堆栈图片")

# 运行简化版本
simple_star_trail_stack()