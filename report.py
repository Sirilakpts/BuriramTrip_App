# report.py
import streamlit as st
import matplotlib.pyplot as plt
import pandas as pd

def show_report():
    st.title("📊 รายงานการท่องเที่ยวจังหวัดบุรีรัมย์")

    # ข้อมูลตัวอย่าง
    categories = ["ธรรมชาติ", "วัฒนธรรม", "กีฬา/กิจกรรม", "อาหาร"]
    counts = [5, 4, 3, 6]

    df = pd.DataFrame({
        "หมวดหมู่": categories,
        "จำนวนสถานที่": counts
    })

    # ตารางสรุป
    st.subheader("📋 ตารางสรุปสถานที่ท่องเที่ยว")
    st.dataframe(df)

    # กราฟแท่ง
    st.subheader("📊 จำนวนสถานที่ในแต่ละหมวดหมู่")
    fig, ax = plt.subplots()
    ax.bar(categories, counts, color=["#6fa8dc", "#f6b26b", "#93c47d", "#c27ba0"])
    ax.set_ylabel("จำนวน (แห่ง)")
    ax.set_title("จำนวนสถานที่ท่องเที่ยวแต่ละหมวด")
    st.pyplot(fig)

    # กราฟวงกลม
    st.subheader("🥧 สัดส่วนสถานที่ท่องเที่ยว")
    fig2, ax2 = plt.subplots()
    ax2.pie(counts, labels=categories, autopct='%1.1f%%', startangle=90)
    ax2.axis("equal")
    st.pyplot(fig2)

    # ปุ่มดาวน์โหลดรายงาน (CSV)
    st.download_button(
        label="⬇️ ดาวน์โหลดรายงาน (CSV)",
        data=df.to_csv(index=False).encode("utf-8"),
        file_name="buriram_report.csv",
        mime="text/csv"
    )
