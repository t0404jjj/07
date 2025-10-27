import streamlit as st
from datetime import datetime, timedelta
from datetime import datetime, time
import pandas as pd
from io import StringIO
from PIL import Image
import io

st.set_page_config(page_title="个人简历生成器", page_icon="", layout="wide")

st.title("个人简历生成器")
st.text('使用streamlit创建您的个性化简历')

c1,c2=st.columns([1,2])
with c1:
    st.subheader("个人信息表单")
    name = st.text_input('姓名', autocomplete='name')
    zhiwei = st.text_input('职位', autocomplete='zhiwei')
    number = st.text_input('电话', autocomplete='number')
    email = st.text_input('邮箱', autocomplete='email')    
    date = st.date_input("出生日期", value=None)
    sex = st.radio(
      '性别',
      ['男', '女', '其他'],
    horizontal=True,
    label_visibility='hidden'
    )
    xueli = st.selectbox(
        '学历',
        ['高中','专科', '本科', '硕士','博士'],
    label_visibility='collapsed'
    )
    
    options_2 = st.multiselect(
            '选择你的语言能力',
            ['中文', '英语', '日语', '德语', '西班牙语'])
    options_3 = st.multiselect(
            '选择你的技能',
            ['Python', 'Java', 'SQL', '项目管理', '数据分析'])   
    jingyan = st.slider('工作经验(年)', 0, 30)
    money = st.slider(
    '选择一组范围',
    5000.0, 50000.0, (10000.0, 18000.0))
    jianjie=st.text_area(label='个人简历：', placeholder='请简要介绍您的专业背景、职业目标和个人特点...')
    w3 = st.time_input("每日最佳联系时间段", datetime(2019, 7, 6, 21, 15))
    # 1. 创建文件上传组件，仅允许图片类型
    uploaded_img = st.file_uploader("选择一张图片上传", type=["jpg", "jpeg", "png", "gif"])

    # 2. 若上传了文件，则读取并展示
    if uploaded_img is not None:
    # 读取图片文件（通过PIL处理，兼容多种格式）
       img = Image.open(uploaded_img)
       





with c2:
    st.subheader("简历实时预览")
    st.image(img)
    st.header(name)
    a1,a2=st.columns([2,2])
    with a1:                  
        st.write('职位：', zhiwei)
        st.write('电话：', number)
        st.write('邮箱：', email)
        st.write("出生日期:", date)
        st.write('性别',sex)
    st.subheader("个人简介")
    st.write(jianjie)
    
    with a2:
        st.write('学历:',xueli)
        s = ''
        for i in options_2:
            s = s + i
        st.write('语言能力:', s)
        w = ''
        for i in options_3:
            w = w + i
        st.write('技能:',w)
        st.write("工作经验:", jingyan)
        st.write('期望薪资：', money)
        st.write("最佳联系时间:", w3)












