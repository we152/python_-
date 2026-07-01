import requests
import csv
from lxml import html

# 常量
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Referer": "https://movie.douban.com/",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8",
    "Accept-Language": "zh-CN,zh;q=0.9",
    # ⚠️ 把下面 "你的Cookie" 替换成浏览器里实际复制的 Cookie 字符串
    "Cookie": "bid=hmbm2X4pUso; ll=\"118237\"; __yadk_uid=85LgfdVLSBVUv3EtFDdflSMF2cbMNvCz; _pk_id.100001.4cf6=ba8c7b3b982916d8.1781613589.; _pk_ref.100001.4cf6=%5B%22%22%2C%22%22%2C1781696342%2C%22https%3A%2F%2Fcn.bing.com%2F%22%5D; _pk_ses.100001.4cf6=1; _vwo_uuid_v2=DAA05DBB11EA8DE7E0A84A5D94C49C9E1|fa9e0b50237db81effc55f636f910ca1; ap_v=0,6.0; __utma=223695111.1137591780.1781613589.1781692500.1781696342.3; __utmb=223695111.0.10.1781696342; __utmc=223695111; __utmz=223695111.1781696342.3.3.utmcsr=cn.bing.com|utmccn=(referral)|utmcmd=referral|utmcct=/"

}

DOU_BASE_URL = "https://movie.douban.com"
DOU_TOP_URL = "https://movie.douban.com/top250"


# 获取电影详情
def get_movie_info(movie_info_url, session):
    movie_response = session.get(movie_info_url, headers=HEADERS, timeout=60)
    movie_doc = html.fromstring(movie_response.text)
    movie_names = movie_doc.xpath('//*[@id="content"]/h1/span[1]/text()')
    movie_years = movie_doc.xpath('//*[@id="content"]/h1/span[2]/text()')
    # 导演、主演等信息也可以在这里继续解析
    return {
        "title": movie_names[0] if movie_names else "",
        "year": movie_years[0].strip("()") if movie_years else "",
    }


# 主函数
def main():
    session = requests.Session()
    session.headers.update(HEADERS)

    # 先访问一次首页，建立会话
    session.get(DOU_BASE_URL, timeout=60)

    # 1. 请求 Top250 榜单
    response = session.get(DOU_TOP_URL, timeout=60)
    document = html.fromstring(response.text)
    movie_list = document.xpath('//ol[@class="grid_view"]/li')

    all_movies = []

    # 2. 遍历电影列表，逐个获取详情
    for movie in movie_list:
        movie_urls = movie.xpath("./div[@class='item']/div[@class='pic']/a/@href")
        if movie_urls:
            # 如果已经是完整 URL 则直接使用，否则拼接
            href = movie_urls[0]
            if href.startswith("http"):
                movie_info_url = href
            else:
                movie_info_url = DOU_BASE_URL + href
            movie_info = get_movie_info(movie_info_url, session)
            print("获取到：", movie_info)
            all_movies.append(movie_info)

    # 3. 保存数据
    save_all_movies(all_movies)


# 保存电影数据为 csv 文件
def save_all_movies(all_movies):
    if not all_movies:
        print("没有数据可保存")
        return
    with open("douban_top250.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["title", "year"])
        writer.writeheader()
        writer.writerows(all_movies)
    print(f"已保存 {len(all_movies)} 条数据到 douban_top250.csv")


if __name__ == '__main__':
    main()









