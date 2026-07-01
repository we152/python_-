"""
销售统计分析
功能：对销售数据进行多维度统计分析并可视化
作者：自动生成
日期：2026-06-21
"""

import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.axes import Axes
from typing import Tuple, Optional
import os


def setup_chinese_font():
    """
    设置matplotlib中文显示
    
    Returns:
        None
    """
    plt.rcParams['font.sans-serif'] = ['SimHei']
    plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示问题


def load_sales_data(file_path: str) -> pd.DataFrame:
    """
    加载销售数据并进行预处理
    
    Args:
        file_path: CSV文件路径
        
    Returns:
        处理后的DataFrame
    """
    df = pd.read_csv(file_path)
    
    # 转换日期格式，处理不同的日期分隔符
    df['订单日期'] = df['订单日期'].str.replace('/', '-')
    df['订单日期'] = pd.to_datetime(df['订单日期'])
    
    return df


def plot_daily_sales_trend(df: pd.DataFrame, ax: Axes) -> None:
    """
    统计每天销售额的变化趋势（折线图）
    
    Args:
        df: 销售数据DataFrame
        ax: matplotlib子图对象
    """
    # 按日期分组统计销售金额
    daily_sales = df.groupby('订单日期')['销售金额'].sum().reset_index()
    daily_sales = daily_sales.sort_values('订单日期')
    
    # 绘制折线图
    ax.plot(daily_sales['订单日期'], daily_sales['销售金额'], 
            marker='o', linewidth=2, markersize=6, color='#2196F3')
    ax.set_title('每天销售额变化趋势', fontsize=16, fontweight='bold')
    ax.set_xlabel('日期', fontsize=12)
    ax.set_ylabel('销售金额（元）', fontsize=12)
    ax.grid(True, linestyle='--', alpha=0.5)
    ax.tick_params(axis='x', rotation=45)


def plot_city_sales_comparison(df: pd.DataFrame, ax: Axes) -> None:
    """
    统计对比不同城市的累计销售量（柱状图）
    
    Args:
        df: 销售数据DataFrame
        ax: matplotlib子图对象
    """
    # 按城市分组统计累计销售量
    city_sales = df.groupby('客户所在城市')['销售数量'].sum().reset_index()
    city_sales = city_sales.sort_values('销售数量', ascending=False)
    
    # 绘制柱状图
    ax.bar(city_sales['客户所在城市'], city_sales['销售数量'], 
           color='steelblue', edgecolor='black', width=0.5)
    ax.set_title('不同城市累计销售量对比', fontsize=16, fontweight='bold')
    ax.set_xlabel('城市', fontsize=12)
    ax.set_ylabel('累计销售量', fontsize=12)
    ax.grid(axis='y', linestyle='--', alpha=0.5)
    ax.tick_params(axis='x', rotation=45)


def plot_product_category_distribution(df: pd.DataFrame, ax: Axes) -> None:
    """
    统计不同产品类型对应的订单比例（饼状图）
    
    Args:
        df: 销售数据DataFrame
        ax: matplotlib子图对象
    """
    # 按产品类别分组统计订单数量
    product_orders = df.groupby('产品类别').size()
    
    # 绘制饼状图
    colors = plt.cm.Set3.colors[:len(product_orders)]
    ax.pie(product_orders, labels=product_orders.index, autopct='%1.1f%%',
           startangle=90, colors=colors, shadow=True, explode=[0.05] * len(product_orders))
    ax.set_title('不同产品类型订单比例', fontsize=16, fontweight='bold')


def plot_payment_method_distribution(df: pd.DataFrame, ax: Axes) -> None:
    """
    统计不同支付方式对应的订单比例（饼状图）
    
    Args:
        df: 销售数据DataFrame
        ax: matplotlib子图对象
    """
    # 按支付方式分组统计订单数量
    payment_orders = df.groupby('支付方式').size()
    
    # 绘制饼状图
    colors = plt.cm.Set2.colors[:len(payment_orders)]
    ax.pie(payment_orders, labels=payment_orders.index, autopct='%1.1f%%',
           startangle=90, colors=colors, shadow=True, explode=[0.05] * len(payment_orders))
    ax.set_title('不同支付方式订单比例', fontsize=16, fontweight='bold')


def create_subplots(nrows: int = 2, ncols: int = 2, 
                    figsize: Tuple[int, int] = (20, 15), 
                    dpi: int = 100) -> Tuple[plt.Figure, Axes]:
    """
    创建子图布局
    
    Args:
        nrows: 行数
        ncols: 列数
        figsize: 画布大小
        dpi: 分辨率
        
    Returns:
        figure和axes对象
    """
    figure, axes = plt.subplots(nrows=nrows, ncols=ncols, 
                                figsize=figsize, dpi=dpi)
    return figure, axes


def generate_sales_analysis_report(data_file: str, 
                                   output_file: Optional[str] = None,
                                   show_plot: bool = True) -> None:
    """
    生成完整的销售分析报告
    
    Args:
        data_file: 数据文件路径
        output_file: 输出图片文件路径（可选）
        show_plot: 是否显示图表
    """
    # 设置中文显示
    setup_chinese_font()
    
    # 加载数据
    print(f"正在加载数据: {data_file}")
    df = load_sales_data(data_file)
    print(f"数据加载完成，共 {len(df)} 条记录\n")
    
    # 创建子图
    figure, axes = create_subplots()
    axes1: Axes = axes[0, 0]
    axes2: Axes = axes[0, 1]
    axes3: Axes = axes[1, 0]
    axes4: Axes = axes[1, 1]
    
    # 生成各个图表
    print("正在生成图表...")
    plot_daily_sales_trend(df, axes1)
    print("✓ 每天销售额变化趋势图完成")
    
    plot_city_sales_comparison(df, axes2)
    print("✓ 不同城市累计销售量对比图完成")
    
    plot_product_category_distribution(df, axes3)
    print("✓ 不同产品类型订单比例图完成")
    
    plot_payment_method_distribution(df, axes4)
    print("✓ 不同支付方式订单比例图完成")
    
    # 调整布局，增加子图间距
    plt.tight_layout(pad=3.0, h_pad=4.0, w_pad=3.0)
    
    # 保存图片
    if output_file:
        output_dir = os.path.dirname(output_file)
        if output_dir and not os.path.exists(output_dir):
            os.makedirs(output_dir)
        plt.savefig(output_file, dpi=150, bbox_inches='tight')
        print(f"\n图表已保存至: {output_file}")
    
    # 显示图表
    if show_plot:
        plt.show()
    
    print("\n销售统计分析完成！")


def main():
    """
    主函数
    """
    # 文件路径配置
    current_dir = os.path.dirname(os.path.abspath(__file__))
    data_file = os.path.join(current_dir, 'data', '销售统计处理后.csv')
    output_file = os.path.join(current_dir, 'data', '销售统计.png')
    
    # 检查数据文件是否存在
    if not os.path.exists(data_file):
        print(f"错误：数据文件不存在 - {data_file}")
        return
    
    # 生成销售分析报告
    generate_sales_analysis_report(
        data_file=data_file,
        output_file=output_file,
        show_plot=True
    )


if __name__ == '__main__':
    main()
