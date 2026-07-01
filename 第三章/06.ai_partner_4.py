import streamlit as st
import os
from openai import OpenAI
from datetime import datetime
import json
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
#会话标识函数
def get_session_id():
    return datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
#保存会话信息函数
def save_session():
    if st.session_state.session_id:
        # 构建新的会话信息
        session_data = {
            "session_id": st.session_state.session_id,
            "nick_name": st.session_state.nick_name,
            "nature": st.session_state.nature,
            "messages": st.session_state.messages
        }
        # 如果sessions 目录不存在,则创建
        if not os.path.exists("sessions"):
            os.mkdir("sessions")
        # 保存会话数据
        with open(f"sessions/{st.session_state.session_id}.json", "w", encoding="utf-8") as f:
            json.dump(session_data, f, ensure_ascii=False, indent=4)

#加载所有的会话列表函数
def load_sessions():
    session_list = []
    #遍历sessions目录下的所有文件
    if os.path.exists("sessions"):
        file_list = os.listdir("sessions")
        for filename in file_list:
            if filename.endswith(".json"):
                session_list.append(filename[:-5])
    session_list.sort(reverse=True)
    return session_list
#加载指定会话信息
def load_session(session_name):
    try:
        if os.path.exists(f"sessions/{session_name}.json"):
            with open(f"sessions/{session_name}.json", "r", encoding="utf-8") as f:
                session_data = json.load(f)
                st.session_state.nick_name = session_data["nick_name"]
                st.session_state.nature = session_data["nature"]
                st.session_state.messages = session_data["messages"]
                st.session_state.session_id = session_name
    except Exception as e:
        print("加载会话信息失败!", e)
#删除会话信息函数
def delete_session(session_name):
    try:
        if os.path.exists(f"sessions/{session_name}.json"):
            os.remove(f"sessions/{session_name}.json")
            #如果删除当前会话,则需要更新消息列表
            if session_name == st.session_state.session_id:
                st.session_state.messages = []
                st.session_state.session_id = get_session_id()
    except Exception as e:
        print("删除会话失败!", e)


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
#会话标识
if "session_id" not in st.session_state:
    st.session_state.session_id = get_session_id()

#展示聊天信息
st.text(f"会话名称:{st.session_state.session_id}")
for message in st.session_state.messages:
    st.chat_message(message["role"]).write(message["content"])

#左侧侧边栏-with:streamlit中的上下文管理器
with st.sidebar:
    #会话信息
    st.subheader("AI控制面板")
    #新建会话
    if st.button("新建会话", width="stretch", icon="✏️"):
        #1.保存当前会话信息
        save_session()
        #2.创建新的会话信息
        if st.session_state.messages:#聊天信息不为空,True
            st.session_state.messages = []
            st.session_state.session_id = get_session_id()
            save_session()
            st.rerun ()#重新运行当前页面
    #会话历史
    st.text("会话历史")
    session_list = load_sessions()
    for session in session_list:
        col1,col2 = st.columns([4,1])
        with col1:
            #显示会话信息
            #三元运算符:如果条件为真,则返回第一个值,否则返回第二个值-->语法:值1 if 条件 else 值2
            if st.button(session, width="stretch", icon="📄", key=f"load_{session}", type="primary" if session == st.session_state.session_id else "secondary"):
                load_session(session)
                st.rerun ()
        with col2:
            #删除按钮
            if st.button("", width="stretch", icon="❌️", key=f"delete_{session}"):
                 delete_session(session)
                 st.rerun ()

    #分隔线
    st.divider()
    #伴侣信息
    st.subheader("伴侣信息")
    #昵称输入框
    nick_name = st.text_input("昵称",placeholder="请输入昵称",value=st.session_state.nick_name)
    if nick_name:
        st.session_state.nick_name = nick_name
    #性格输入框
    nature = st.text_area("性格",placeholder="请输入性格",value=st.session_state.nature)
    if nature:
        st.session_state.nature = nature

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
    #保存会话信息
    save_session()