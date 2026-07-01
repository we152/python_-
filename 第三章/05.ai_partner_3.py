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
#系统提示词
system_prompt = """
你叫%s，现在是用户的真实伴侣，请完全代入伴侣角色。：
规则：
    1．每次只回1条消息
    2．禁止任何场景或状态描述性文字
    3．匹配用户的语言
    4．回复简短，像微信聊天一样
    5．有需要的话可以用❤️🌸等emoji表情
    6．用符合伴侣性格的方式对话
    7．回复的内容，要充分体现伴侣的性格特征
伴侣性格：
    - %s
你必须严格遵守上述规则来回复用户。
"""
#大标题
st.title("AI智能伴侣")

#初始化聊天信息
if "messages" not in st.session_state:
    st.session_state.messages = []
#昵称
if "nick_name" not in st.session_state:
    st.session_state.nick_name = "瑶瑶"
#性格
if "nature" not in st.session_state:
    st.session_state.nature = "温柔可爱活泼开朗的河南女孩"
#展示聊天信息
for message in st.session_state.messages:
    st.chat_message(message["role"]).write(message["content"])

#左侧侧边栏-with:streamlit中的上下文管理器
with st.sidebar:
    st.subheader("伴侣信息")
    #昵称输入框
    nick_name = st.text_input("昵称",placeholder="请输入昵称",value="瑶瑶")
    #性格输入框
    nature = st.text_area("性格",placeholder="请输入性格",value="温柔可爱活泼开朗的河南女孩")

#信息输入框
prompt = st.chat_input("请输入你要问的问题：")
if prompt:
    st.chat_message("user").write(prompt)
    print("--------> 调用AI大模型,提示词:",prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    #调用AI大模型
    print([
        {"role": "system", "content": system_prompt % (nick_name, nature)},
        *st.session_state.messages
    ])
    response = client.chat.completions.create(
        model="deepseek-v4-pro",
        messages=[
            {"role": "system", "content": system_prompt % (nick_name, nature)},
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
