import requests
import csv
from lxml import html

#常量
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}
DOU_TOP_URL = "https://movie.douban.com/top250"

#保存电影数据为csv文件
def save_all_movies(all_movies):
    pass

#获取电影详情
def get_movie_info(movie_info_url):
    pass

#主函数定义核心逻辑
def main():
    #1.发送请求,获取高分电影榜单数据
    response = requests.get(DOU_TOP_URL, headers=HEADERS, timeout=60)
    #2.解析数据获取电影列表
    document = html.fromstring(response.text)
    movie_list = document.xpath('//ol[@class="grid_view"]/li')
    #3.遍历电影列表,获取电影详情
    all_movies = []
    for movie in movie_list:
        movie_urls = movie.xpath("./div[@class='item']/div[@class='pic']/a/@href")
        if movie_urls:
            #电影详情的url
            movie_info_url = movie_urls[0]
            #发送请求,获取电影详情数据
            movie_info = get_movie_info(movie_info_url)
            all.movies.append(movie_info)
    #4.保存数据为csv文件
    save_all_movies(all_movies)

if __name__ == '__main__':
    main()








