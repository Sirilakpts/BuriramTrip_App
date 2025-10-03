import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt



def show_dashboard():
    # =======================
    # Hero Section
    # =======================
    st.markdown("""
        <div style="text-align:center; padding: 30px 0;">
            <h1 style="font-size:30px; margin-bottom:0;">📊 แดชบอร์ดท่องเที่ยวบุรีรัมย์</h1>
            <p style="font-size:20px; color:#555;">สรุปข้อมูลและสถิติการท่องเที่ยว จังหวัดบุรีรัมย์</p>
        </div>
    """, unsafe_allow_html=True)

    # =======================
    # Fake Data
    # =======================
    data = {
        "ประเภทสถานที่": ["ธรรมชาติ", "สถานที่สำคัญ", "กีฬา/กิจกรรม", "อาหาร"],
        "นักท่องเที่ยว (คน)": [12000, 18000, 15000, 20000]
    }
    df = pd.DataFrame(data)

    # =======================
    # Cards แสดงข้อมูลสรุป
    # =======================
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("🌳 ธรรมชาติ", f"{df['นักท่องเที่ยว (คน)'][0]:,} คน")
    col2.metric("🏰 สถานที่สำคัญ", f"{df['นักท่องเที่ยว (คน)'][1]:,} คน")
    col3.metric("⚽ กีฬา/กิจกรรม", f"{df['นักท่องเที่ยว (คน)'][2]:,} คน")
    col4.metric("🍜 อาหาร", f"{df['นักท่องเที่ยว (คน)'][3]:,} คน")

    # =======================
    # กราฟแท่ง
    # =======================
    st.markdown("## 📊 นักท่องเที่ยวแยกตามประเภทสถานที่")
    fig, ax = plt.subplots()
    ax.bar(df["ประเภทสถานที่"], df["นักท่องเที่ยว (คน)"])
    ax.set_ylabel("จำนวนนักท่องเที่ยว (คน)")
    ax.set_title("นักท่องเที่ยวแยกตามประเภท")
    st.pyplot(fig)

    # =======================
    # Tabs (รายละเอียด)
    # =======================
    st.markdown("## 🔎 ข้อมูลเชิงลึก")
    tab1, tab2 = st.tabs(["📌 ตารางข้อมูล", "📈 สัดส่วน (%)"])

    with tab1:
        st.dataframe(df)

    with tab2:
        fig2, ax2 = plt.subplots()
        ax2.pie(df["นักท่องเที่ยว (คน)"], labels=df["ประเภทสถานที่"], autopct='%1.1f%%', startangle=90)
        ax2.axis("equal")
        st.pyplot(fig2)

    # =======================
    # Call to Action
    # =======================
    st.markdown("""
        <div style="text-align:center; margin-top:50px;">
            <h2>🚀 ใช้ข้อมูลนี้ในการตัดสินใจวางแผนท่องเที่ยว</h2>
            <p>ดูข้อมูลและสถิติ เพื่อเลือกทริปที่ตรงใจมากที่สุด!</p>
        </div>
    """, unsafe_allow_html=True)
