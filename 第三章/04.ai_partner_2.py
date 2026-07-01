import streamlit as st
import os
from openai import OpenAI
#设置页面的配置项
st.set_page_config(
    page_title="AI智能伴侣",
    page_icon="💗",
    #布局
    layout="wide",
    #控制的侧边栏的状态
    initial_sidebar_state="expanded",
    menu_items={}
)
#APIkey客户端调用
client = OpenAI(
    api_key=os.environ.get('DEEPSEEK_API_KEY'),
    base_url="https://api.deepseek.com")

#大标题
st.title("AI智能伴侣")

#初始化聊天信息
if "messages" not in st.session_state:
    st.session_state.messages = []

#展示聊天信息
for message in st.session_state.messages:
    st.chat_message(message["role"]).write(message["content"])


#系统提示词
system_prompt = "你是一个AI助理,你的名字叫瑶瑶,请你用温柔可爱的语气回答问题."


#信息输入框
prompt = st.chat_input("请输入你要问的问题：")
if prompt:
    st.chat_message("user").write(prompt)
    print("--------> 调用AI大模型,提示词:",prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    #调用AI大模型
    print([
        {"role": "system", "content": system_prompt},
        *st.session_state.messages
    ])
    response = client.chat.completions.create(
        model="deepseek-v4-pro",
        messages=[
            {"role": "system", "content": system_prompt},
            *st.session_state.messages
        ],
        stream=True,
        reasoning_effort="high",
        extra_body={"thinking": {"type": "enabled"}}
    )
    # 输出AI大模型返回的结果
    # st.chat_message("assistant").write(response.choices[0].message.content)
    # print(response.choices[0].message.content)
    # 输出AI大模型返回的流式结果
    response_message = st.empty()#创建一个空组件,用于展示大模型返回的结果
    full_response = ""

    for chunk in response:
        if chunk.choices[0].delta.content:
            content = chunk.choices[0].delta.content
            full_response += content
            response_message.chat_message("assistant").write(full_response)

    #保存大模型返回的结果
    st.session_state.messages.append({"role": "assistant", "content": full_response})
