"""
演示 pytest_demo 包的不同导入方式
"""

# 方式1: 导入包，然后使用包.类
import sys
sys.path.append('src')  # 添加src到路径

import pytest_demo
calc1 = pytest_demo.Calculator()
print("方式1 - 导入包:", calc1.add(5, 3))

# 方式2: 从包直接导入类
from pytest_demo import Calculator
calc2 = Calculator()
print("方式2 - 从包导入类:", calc2.multiply(4, 6))

# 方式3: 导入所有公共对象（由__all__控制）
from pytest_demo import *
calc3 = Calculator()
print("方式3 - 导入所有公共对象:", calc3.divide(10, 2))

# 方式4: 直接从模块导入
from pytest_demo.calculator import Calculator
calc4 = Calculator()
print("方式4 - 从模块导入:", calc4.power(2, 3))

print("\n所有导入方式都成功！")