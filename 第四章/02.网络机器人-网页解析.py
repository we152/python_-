import requests
from lxml import html

# 定义url
target_url = "https://www.tiobe.com/tiobe-index/"

# 设置请求头，模拟浏览器访问，避免被反爬机制拦截
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
}

# 发送get请求获取数据
response = requests.get(target_url, headers=headers)
response.encoding = 'utf-8'  # 确保中文编码正确

# 将数据转换成html对象
document = html.fromstring(response.text)

# 解析编程语言排行信息
# TIOBE 索引页面通常使用表格展示数据，或者通过特定的 class 标识列表项
# 常见的 XPath 路径可能需要根据网站实际结构调整，以下尝试提取表格中的行数据
# 注意：TIOBE 网站结构可能变化，这里提供一种基于常见表格结构的解析方式
# 假设数据在 class 为 'table-top20' 或类似结构的表格中

# 尝试提取表格中的所有行 (tr)
# 通常第一行是表头，后续行是数据
rows = document.xpath('//table[contains(@class, "top20")]//tr')

if not rows:
    # 如果上述路径无效，尝试更通用的路径，或者检查是否有 div 列表结构
    # TIOBE 有时也使用 div 结构，例如 //div[@class='row'] 等
    # 这里为了鲁棒性，我们打印出前几个可能的候选元素标签以便调试
    print("未找到预期的表格结构，尝试其他常见路径...")
    # 备选方案：查找包含语言名称的特定元素
    # 例如：//td[@class='position'] 或 //span[@class='language-name']
    # 由于无法实时查看网页源码，这里提供一个基于标准表格结构的通用解析逻辑
    
    # 重新尝试查找所有 tr 元素，不限定特定 class，但限制在主要内容区域
    rows = document.xpath('//main//table//tr | //div[@id="main"]//table//tr')

print(f"找到 {len(rows)} 行数据")

# 提取并打印排行信息
for index, row in enumerate(rows):
    # 提取每一列的数据 (td)
    cols = row.xpath('.//td')
    if len(cols) >= 3:  # 确保至少有排名、语言名、评分等关键列
        rank = cols[0].text_content().strip() if len(cols) > 0 else "N/A"
        language = cols[2].text_content().strip() if len(cols) > 2 else "N/A" # 通常第3列是语言名，第1列是排名，第2列可能是趋势图
        rating = cols[4].text_content().strip() if len(cols) > 4 else "N/A"   # 评分通常在后面几列
        
        # 跳过表头（如果第一行是表头，rank 可能是 "Position" 或类似文字）
        if rank.isdigit() or (index > 0):
            print(f"排名: {rank}, 语言: {rating}, 评分: {language}")

