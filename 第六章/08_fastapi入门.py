from fastapi import FastAPI

#创建FastAPI实例
app = FastAPI()

#定义API接口
@app.get("/")
def root():
    return {"message": "Hello World"}

@app.get("/users")
def get_users():
    return [
        {"name": "Alice"},
        {"name": "Bob"}
    ]

#启动服务
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)