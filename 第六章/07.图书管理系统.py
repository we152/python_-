from abc import ABC, abstractmethod #抽象类,抽象方法
import json
#书籍类
class Book:
    def __init__(self, book_id, title, author, total_num):
        self.book_id = book_id        # 书籍编号
        self.title = title            # 书籍标题
        self.author = author          # 书籍作者
        self.total_num = total_num    # 书籍总数
        self.__available_num = total_num # 可用数量

    def borrow_book(self): # 借书
        if self.__available_num > 0:
            self.__available_num -= 1
            return True
        else:
            return False

    def return_book(self): # 还书
        self.__available_num += 1

    def get_available_num(self): # 获取可用数量
        return self.__available_num

#会员类
class Member(ABC):
    def __init__(self, member_id, name, password):
        self.member_id = member_id    # 会员编号
        self.name = name              # 会员姓名
        self.__password = password    # 会员密码
        self.__borrowed_books = []    # 借阅书籍列表

    def borrow_book(self, book): # 借书
        # 判断会员是否已达借阅书籍上限
        if len(self.__borrowed_books) >= self.get_max_books():
            print("借阅失败,您的借阅数量已达上限!")
            return  False

        # 判断书籍是否可借
        if book.borrow_book():
            self.__borrowed_books.append(book)
            print(f"{self.name}成功借阅了《{book.title}》")
            return True
        else:
            print(f"{self.name}借阅《{book.title}》失败,该书籍已无库存")
            return False

    def return_book(self, book): # 还书
        # 判断书籍是否可还
        if book in self.__borrowed_books:
            self.__borrowed_books.remove(book)
            book.return_book()
            print(f"{self.name}已成功归还图书《{book.title}》")
        else:
            print(f"{self.name}没有借阅《{book.title}》")

    def get_password(self): # 获取密码
        return self.__password

    def get_borrowed_books(self): # 获取已借阅书籍列表
        return self.__borrowed_books

    # 获取最大借阅数量
    @abstractmethod
    def get_max_books(self) -> int:
        pass

#普通会员类
class NormalMember(Member):
    def get_max_books(self) -> int:
        return 3

#VIP会员类
class VIPMember(Member):
    def __init__(self, member_id, name, password, vip_level):
        super().__init__(member_id, name, password)
        self.vip_level = vip_level # 会员等级

    def get_max_books(self) -> int:
        return 6 + self.vip_level

class LibrarySystem:
    def __init__(self):
        self.books = {}
        self.members = {}
        self.current_member: Member|None = None
        # 加载数据(书籍,会员)
        self.load_books_data ()
        self.load_members_data ()

    def load_books_data(self):
        # 加载书籍数据
        with open("data/books.json", "r", encoding="utf-8") as f:
            books_data = json.load(f)
            for book in books_data:
                self.books[book['编号']] = Book(book['编号'], book['标题'], book['作者'], book['数量'])
            print("已加载书籍数据")

    def load_members_data(self):
        # 加载会员数据
        with open("data/members.json", "r", encoding="utf-8") as f:
            members_data = json.load(f)
            for member in members_data:
                if member['卡号'].startswith("N"):
                    self.members[member['卡号']] = NormalMember(member['卡号'], member['姓名'], member['密码'])
                elif member['卡号'].startswith("V"):
                    self.members[member['卡号']] = VIPMember(member['卡号'], member['姓名'], member['密码'], member['会员等级'])
            print("已加载会员数据")

    def login(self): # 登录
        while True:
            print("登录")
            member_id = input("请输入会员卡号:")
            password = input("请输入密码:")

            # 判断会员是否存在
            if member_id not in self.members:
                print("登录失败,会员不存在")
                continue

            # 判断密码是否正确
            member = self.members[member_id]
            if member.get_password() == password:
                print(f"登录成功,欢迎您{member.name}")
                self.current_member = member
                return True
            else:
                print("登录失败,密码错误")
                continue

    def borrow_book(self): # 借阅图书
        #展示当前图书列表
        for book in self.books.values():
            print(f"编号:{book.book_id}  标题:{book.title}  作者:{book.author}  数量:{book.total_num} 可用数量:{book.get_available_num()}")
        #获取借阅图书编号
        book_id = input("请输入要借阅的图书编号:")
        if book_id not in self.books:
            print("借阅失败,图书不存在")
            return
        self.current_member.borrow_book(self.books[book_id])

    def return_book(self): #归还图书
        borrowed_books = self.current_member.get_borrowed_books()
        print("已借阅图书列表:")
        for book in borrowed_books:
            print(f"编号:{book.book_id}  标题:{book.title}")
        book_id = input("请输入要归还的图书编号:")

        if book_id not in self.books:
            print("归还失败,图书不存在")
            return
        self.current_member.return_book(self.books[book_id])

    def show_borrowed_books(self): # 查看已借阅图书
        borrowed_books = self.current_member.get_borrowed_books()
        if len(borrowed_books) > 0:
            print("已借阅的图书列表")
            for book in borrowed_books:
                print(f"编号:{book.book_id}  标题:{book.title}")
        else:
            print("您没有借阅图书")

    def run(self):
        if self.login():
            while True:
                print("\n1.借阅图书")
                print("2.归还图书")
                print("3.查看借阅")
                print("4.退出系统")

                choice = input("请选择1-4:")
                match choice:
                    case "1":
                       self.borrow_book()
                    case "2":
                       self.return_book()
                    case "3":
                       self.show_borrowed_books()
                    case "4":
                       print("退出系统")
                       break
                    case _:
                       print("无效的选择,请重新选择!")

if __name__ == "__main__":
    ls = LibrarySystem()
    ls.run()
