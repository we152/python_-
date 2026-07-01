import streamlit as st
#标题
st.title("StreamLit 入门演示")
st.header("StreamLit 一级标题")
st.subheader("StreamLit 二级标题")
#图片
st.image("resources/cat.jpg")
#音频
st.audio("resources/Super Lucky-背景音乐 纯音乐 (Rippling丨荡漾).mp3")
#视频
st.video("resources/毛泽东与枪.mp4")
#Logo
st.logo("resources/证书.png")
#表格
student_data = {
    "姓名": ["王林", "李慕婉", "贝罗"],
    "学号":["123", "234", "345"],
    "语文":["95", "99", "91"],
    "数学":["85", "95", "100"],
     "英语":["88", "97", "86"]
}
st.table(student_data)
#输入框
#普通输入框
name = st.text_input("请输入名字")
st.write(f"您输入的姓名为:{name}")
#密码输入框
password = st.text_input("请输入密码",type="password")
st.write(f"你输入的密码为:{password}")
#单选按钮
gender = st.radio("请输入您的性别",["男","女","无"],index=2)
st.write(f"您的性别为:{gender}")