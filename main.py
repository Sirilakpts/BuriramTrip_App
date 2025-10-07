import streamlit as st
import pandas as pd
import graphviz
import random
import numpy as np
from PIL import Image
import matplotlib.pyplot as plt # Import สำหรับ plt (Matplotlib)
import seaborn as sns           # Import สำหรับ sns (Seaborn)
import matplotlib.font_manager as fm


# ==============================================================================
# [MOCK FUNCTIONS] - ต้องสร้างฟังก์ชันเหล่านี้แทนการ Import เพื่อให้รันในไฟล์เดียวได้
# ==============================================================================

# ------------------------------------------------------------------------------
# 1. Mock Function: build_plan (สำหรับหน้า 'แบบทดสอบแนะนำแผนเที่ยว')
# ------------------------------------------------------------------------------
def build_plan(budget, duration, activity):
    """
    สร้าง Decision Tree แนะนำสถานที่เที่ยวบุรีรัมย์
    Parameters:
        budget (str): งบประมาณ (ใช้แยกเป็นหมวดต่อยอดได้)
        duration (str): จำนวนวัน ("1 วัน" หรือ "2 วันขึ้นไป")
        activity (str): หมวดกิจกรรมที่ผู้ใช้เลือก
    Returns:
        dot (graphviz.Digraph): กราฟ Decision Tree
        recommended_places (list): สถานที่ที่แนะนำตามหมวด
    """
    # ฐานข้อมูลสถานที่
    rules = {
        "ธรรมชาติ/ฟรี": ["วนอุทยานเขากระโดง", "อ่างเก็บน้ำห้วยจระเข้มาก", "สวนลมบุรีรัมย์"],
        "สถานที่สำคัญ": ["อุทยานประวัติศาสตร์พนมรุ้ง", "ปราสาทเมืองต่ำ", "พระบรมราชานุสาวรีย์ฯ"],
        "กิจกรรมหรู/พิเศษ": ["สนามช้างอารีนา", "สนามช้าง อินเตอร์เนชั่นแนล เซอร์กิต", "คาเฟ่สุดชิค"],
    }
    
    # เลือกสถานที่ตามหมวดที่ผู้ใช้เลือก
    recommended_places = rules.get(activity, [])

    # กำหนดจำนวนสถานที่ตามจำนวนวัน
    if duration == "1 วัน":
        recommended_places = recommended_places[:1]  # เลือก 1 แห่ง
    else:
        recommended_places = recommended_places[:2]  # เลือก 2 แห่ง (หรือมากกว่านี้ตามต้องการ)
    
    # สร้าง Graphviz Decision Tree
    dot = graphviz.Digraph(comment='แผนเที่ยวบุรีรัมย์', graph_attr={'rankdir': 'TB'})
    dot.attr('node', shape='box', style='filled', color='#333333', fontname='Tahoma', fontcolor='white')
    
    # ชั้น 1
    dot.node('A', 'คุณอยากเที่ยวแบบไหน?', fillcolor='#4CAF50')
    
    # ชั้น 2 - หมวดกิจกรรม
    for idx, cat in enumerate(rules.keys()):
        node_id = f'B{idx+1}'
        dot.node(node_id, cat, fillcolor='#2196F3')
        dot.edge('A', node_id)
    
    # ชั้น 3 - สถานที่ในหมวดที่เลือก
    cat_node_map = {cat: f'B{i+1}' for i, cat in enumerate(rules.keys())}
    selected_cat_node = cat_node_map.get(activity, None)
    
    if selected_cat_node:
        for i, place in enumerate(recommended_places):
            place_node = f'{selected_cat_node}_{i+1}'
            dot.node(place_node, place, fillcolor='#FF9800')
            dot.edge(selected_cat_node, place_node, label=f"ตัวเลือก {i+1}")
            
            # ชั้น 4 - แสดงวันที่สำหรับหลายวัน
            if duration != "1 วัน":
                day_node = f'{place_node}_day'
                day_label = f"วันที่ {i+1}"
                dot.node(day_node, day_label, fillcolor='#FFC107')
                dot.edge(place_node, day_node)
    
    return dot, recommended_places


# ------------------------------------------------------------------------------
# 2. Mock Function: show_dashboard (สำหรับหน้า 'แดชบอร์ด')
# ------------------------------------------------------------------------------
def show_dashboard():
    """แสดงแดชบอร์ดข้อมูลความถี่สถานที่ท่องเที่ยว"""
    import streamlit as st
    import pandas as pd
    import matplotlib.pyplot as plt
    import seaborn as sns

    # --- ฝังฟอนต์ Google Fonts แบบ portable ---
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Kanit&display=swap');
    html, body, [class*="css"] {
        font-family: 'Kanit', sans-serif;
    }
    </style>
    """, unsafe_allow_html=True)

    st.markdown("## 📊 แดชบอร์ดสรุปความนิยมสถานที่ท่องเที่ยว")
    st.caption("ข้อมูลจากการรวบรวมแผนการเดินทางของนักท่องเที่ยว")

    # --- ข้อมูลจำลอง ---
    data = {
        'สถานที่ท่องเที่ยว': [
            'สนามช้างอารีนา', 'ไม่มีแผนจะไปเที่ยวที่ไหน', 'พระบรมราชานุสาวรีย์ฯ', 
            'ลูกชิ้นยืนกิน', 'วนอุทยานเขากระโดง', 'อุทยานประวัติศาสตร์พนมรุ้ง'
        ],
        'จำนวนการถูกเลือก': [770, 707, 456, 270, 238, 217]
    }
    df_dashboard = pd.DataFrame(data)

    # --- ตัด "ไม่มีแผนจะไปเที่ยวที่ไหน" ออก ---
    df_filtered = df_dashboard[df_dashboard['สถานที่ท่องเที่ยว'] != 'ไม่มีแผนจะไปเที่ยวที่ไหน']

    st.dataframe(df_filtered.style.background_gradient(cmap='YlGn'), use_container_width=True)

    st.markdown("---")
    st.subheader("กราฟแสดงความนิยม (ไม่รวม 'ไม่มีแผน..')")

    # --- สร้างกราฟแท่ง ---
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.bar(
        df_filtered['สถานที่ท่องเที่ยว'],
        df_filtered['จำนวนการถูกเลือก'],
        color=sns.color_palette("viridis", len(df_filtered))
    )
    ax.set_title("สถานที่ท่องเที่ยวที่ได้รับความนิยมสูงสุด", fontsize=20)
    ax.set_ylabel("จำนวนการถูกเลือก (คน)", fontsize=16)

    # --- แก้ xticklabels ให้ภาษาไทยไม่ error ---
    # matplotlib default font จะ render ภาษาไทยได้ถ้า system มีฟอนต์ fallback
    # หรือใช้ฟอนต์ Kanit จาก Google Fonts ด้วยการตั้งชื่อ font ที่ matplotlib รู้จัก
    # แบบง่าย: ไม่กำหนด fontproperties → จะใช้ fallback ของ system
    ax.set_xticklabels(df_filtered['สถานที่ท่องเที่ยว'], rotation=45, ha='right', fontsize=14)

    plt.tight_layout()
    st.pyplot(fig)


# ------------------------------------------------------------------------------
# 3. Mock Function: show_report (สำหรับหน้า 'รายงาน')
# ------------------------------------------------------------------------------
def show_report():
    """แสดงรายงานผลลัพธ์ Association Rules Mining"""
    st.markdown("## 📄 รายงานผลการวิเคราะห์กฎความสัมพันธ์ (Association Rules Mining)")
    st.info("เทคนิคที่ใช้: Apriori Algorithm (Unsupervised Learning) เพื่อค้นหารูปแบบการเดินทาง")

    st.subheader("กฎความสัมพันธ์ 3 อันดับแรก (เรียงตามค่า Lift)")

    # ข้อมูลจำลองกฎความสัมพันธ์ (อิงตามผลลัพธ์ ML)
    data_rules = {
        'antecedents (ถ้าไปที่นี่...)': [
            '{พระบรมราชานุสาวรีย์ฯ, อุทยานประวัติศาสตร์พนมรุ้ง}', 
            '{อุทยานประวัติศาสตร์พนมรุ้ง}', 
            '{วนอุทยานเขากระโดง}'
        ],
        'consequents (...ก็มีแนวโน้มจะไปที่นี่)': [
            '{วนอุทยานเขากระโดง}', 
            '{วนอุทยานเขากระโดง}', 
            '{อุทยานประวัติศาสตร์พนมรุ้ง}'
        ],
        'support': [0.0420, 0.0658, 0.0658],
        'confidence': [0.6271, 0.5346, 0.4874],
        'lift': [4.6428, 3.9576, 3.9576]
    }
    df_rules = pd.DataFrame(data_rules)
    
    st.markdown("---")
    st.dataframe(df_rules, hide_index=True, use_container_width=True)
    
    st.markdown("### 💡 การตีความกฎที่สำคัญที่สุด")
    st.markdown("""
    * **กฎที่ 1 (Lift $\\approx$ 4.64):** **ถ้าไป {พระบรมราชานุสาวรีย์ฯ และ อุทยานประวัติศาสตร์พนมรุ้ง} แล้ว** โอกาสที่จะไป **{วนอุทยานเขากระโดง}** สูงถึง **62.71%** (Confidence) ซึ่งแสดงถึงชุดสถานที่ที่นักท่องเที่ยวตั้งใจไปรวมกันอย่างมาก
    * **ความหมายเชิงธุรกิจ:** สถานที่เหล่านี้ควรถูกรวมไว้ใน **แพ็กเกจทัวร์ 3 สถานที่หลัก** เนื่องจากมีความสัมพันธ์กันอย่างเหนียวแน่น
    """)
    
    st.markdown("### 🚀 แนวทางการนำผลลัพธ์ไปใช้งาน")
    st.markdown("""
    1.  **Recommendation System:** ใช้กฎความสัมพันธ์ในการแนะนำสถานที่ถัดไปแบบอัตโนมัติบนแอปพลิเคชัน
    2.  **Cross-Promotion:** จัดทำโปรโมชันร่วมกันระหว่าง **อุทยานประวัติศาสตร์พนมรุ้ง** และ **วนอุทยานเขากระโดง** เนื่องจากมีความสัมพันธ์แบบสองทิศทางที่แข็งแกร่ง (Lift $\\approx 3.96$)
    3.  **การวางแผนป้ายบอกทาง:** ให้ความสำคัญกับการติดตั้งป้ายบอกทางที่เชื่อมโยงสถานที่ที่มีค่า Lift สูงเข้าด้วยกัน
    """)


# ===========================
# ตั้งค่าพื้นฐานหน้าเว็บ
# ===========================
st.set_page_config(page_title="BRTour", page_icon="🗺️", layout="wide")

# ===========================
# CSS ทำ Sidebar แบบ ChatGPT
# ===========================
st.markdown("""
    <style>
    /* ปรับ sidebar ให้เต็มสูงและสีพื้นหลัง */
    section[data-testid="stSidebar"] {
        background-color: #f7f7f8;
        padding: 15px;
        color: #333;
    }
    /* ปรับปุ่มเมนู */
    .sidebar-title {
        font-weight: bold;
        margin-bottom: 15px;
        font-size: 18px;
    }
    .menu-item {
        display: block;
        padding: 10px 15px;
        border-radius: 8px;
        margin-bottom: 5px;
        color: #333;
        text-decoration: none;
        font-weight: 500;
        transition: all 0.2s;
    }
    .menu-item:hover {
        background-color: #e6e6e6;
        color: black;
    }
    .active {
        background-color: #333 !important;
        color: white !important;
        font-weight: bold;
    }
    </style>
""", unsafe_allow_html=True)

# ===========================
# สร้าง Sidebar Menu
# ===========================
# **อัปเดต:** เพิ่ม 'รายงาน' เข้าไปในเมนู
pages = ["หน้าหลัก", "แบบทดสอบแนะนำแผนเที่ยว", "แดชบอร์ด", "รายงาน"]

# ใช้ query params จำหน้าที่เลือกไว้
query_params = st.query_params
default_page = query_params.get("page", "หน้าหลัก")
page = default_page if default_page in pages else "หน้าหลัก"


# วาด Sidebar Menu
st.sidebar.markdown('<div class="sidebar-title">📂 เมนูหลัก</div>', unsafe_allow_html=True)
for p in pages:
    active_class = "active" if p == page else ""
    # ใช้ st.markdown และ HTML link เพื่อจัดการการเปลี่ยนหน้าผ่าน query parameter
    st.sidebar.markdown(
        f'<a class="menu-item {active_class}" href="?page={p}">{p}</a>', 
        unsafe_allow_html=True
    )

# ===========================
# Content Rendering (แสดงเนื้อหาตามหน้า)
# ===========================

if page == "หน้าหลัก":
    st.title("📌 แนะนำสถานที่ท่องเที่ยวบุรีรัมย์")
    # Hero Section
    st.markdown("""
        <div style="text-align:center; padding: 30px 0;">
            <h1 style="font-size:30px; margin-bottom:0;">🌏 รวมสถานที่ท่องเที่ยวในจังหวัดบุรีรัมย์ ฮิตตลอดกาล ไปกี่ทีก็หลงรัก!</h1>
            <p style="font-size:20px; color:#555;">ค้นพบสถานที่ท่องเที่ยว สนุกครบรส เที่ยวเพลินทุกที่ ทั้งที่เที่ยวธรรมชาติ วัฒนธรรม กีฬา และอาหารขึ้นชื่อ</p>
        </div>
    """, unsafe_allow_html=True)

    # Note: Using placeholder images as image URLs are not available in this environment.
    # Replace these with actual image paths if available.
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.image("assets/Buriram_place.jpg", caption="รวมสถานที่ท่องเที่ยวบุรีรัมย์", width=800)

# ไฮไลท์เด็ดของบุรีรัมย์
    st.markdown("## 🏆 ไฮไลท์เด็ดของบุรีรัมย์")

# ปราสาทหินพนมรุ้ง
    st.markdown("### 🏰 ปราสาทหินพนมรุ้ง")
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.image("assets/Panomrung.jpg", use_container_width=True)  # ภาพอยู่ตรงกลาง
        st.markdown(
            """
            <p style='text-align:left; max-width:800px; margin-top:5px;'>
            มาบุรีรัมย์ทั้งที ขาดที่ “ปราสาทหินพนมรุ้ง” ไปไม่ได้เลย เพราะเป็นทั้งโลโก้จังหวัด โลโก้ทีมฟุตบอล แล้วยังเป็น Unseen Thailand พ่วงด้วยอีกตำแหน่ง ถ้าชอบดูปราสาทหิน บอกเลยว่าที่เที่ยวบุรีรัมย์แห่งนี้มีให้ดูแบบจุใจ และที่นี่คือปราสาทที่ได้ชื่อว่าเป็นปราสาทหินแบบขอมที่มีความสมบูรณ์สวยงามที่สุดของประเทศไทย แถมความ Unseen อยู่ตรงที่ใน 1 ปี จะมีปรากฏการณ์แสงอาทิตย์ลอดผ่านช่องประตูทั้ง 15 บานแบบตรงกันเป๊ะออกมาส่องประกายให้เราได้ดูกันได้แค่ 4 ครั้ง เป็นช่วงเย็น 2 ครั้ง ช่วงเช้า 2 ครั้ง โดยส่วนใหญ่จะอยู่ช่วงเดือนมีนาคม, เมษายน, กันยายน และตุลาคม
            </p>
            """,
        unsafe_allow_html=True
        )

# สนามช้างอารีนา
    st.markdown("### ⚽⚡ สนามช้างอารีน่า")
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.image("assets/sanamchang.jpg", use_container_width=True)
        st.markdown(
            """
            <p style='text-align:left; max-width:800px; margin-top:5px;'>
            สำหรับแฟนฟุตบอลทีมปราสาทสายฟ้า บุรีรัมย์ ยูไนเต็ด ต้องไม่มีใครไม่รู้จักสนามฟุตบอลแห่งนี้ สนามช้างอารีน่าสามารถรองรับแฟนฟุตบอลได้ถึง 32,600 ที่นั่ง และยังเปิดให้เข้าชมฟรีทุกวัน นอกจากนี้ยังมีร้านขายของที่ระลึกของสโมสรฟุตบอลบุรีรัมย์ ยูไนเต็ด ใครที่เป็นสาวกทีมนี้ต้องมาเช็กอินแล้ว รับรองว่าที่เที่ยวบุรีรัมย์แห่งนี้จะทำให้คุณประทับใจไม่รู้ลืม            </p>
            """,
        unsafe_allow_html=True
        )
    

# ลูกชิ้นยืนกิน
    st.markdown("### 🍢 ลูกชิ้นยืนกิน")
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.image("assets/food_lisa.jpeg", use_container_width=True)
        st.markdown(
            """
            <p style='text-align:left; max-width:800px; margin-top:5px;'>
            ที่เที่ยวบุรีรัมย์สุดฮอตที่โด่งดังไปทั่วโลกจากกระแสลิซ่าวงแบล็กพิงก์ ที่เคยบอกไว้ว่าเป็นอาหารที่อยากกินที่สุดหากได้มาเยือนบ้านเกิดที่บุรีรัมย์ เล่นเอาเป็นกระแสที่ต้องไปชิมให้ได้สักครั้ง โดยร้านลูกชิ้นยืนกินร้านนี้ตั้งอยู่หน้าสถานีรถไฟบุรีรัมย์ แป้งกรอบ เหนียวนุ่ม พร้อมน้ำจิ้มรสเด็ด อยากรู้ว่าอร่อยสมคำร่ำลือหรือไม่ต้องไปลองชิมกันให้ได้นะ            """,
            
        unsafe_allow_html=True
        )

# ลูกชิ้นยืนกิน
    st.markdown("### 💧 อ่างเก็บน้ำห้วยจระเข้มาก")
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.image("assets/chonprathan.webp", use_container_width=True)
        st.markdown(
            """
            <p style='text-align:left; max-width:800px; margin-top:5px;'>
            บริเวณที่เที่ยวบุรีรัมย์แห่งนี้ เป็นแหล่งน้ำเพื่อการชลประทาน มีความอุดมสมบูรณ์ และมีสัตว์นานาชนิดอาศัยอยู่เป็นจำนวนมาก และยังเป็นจุดชมวิวพระอาทิตย์ตกที่สวยอีกแห่งหนึ่งของบุรีรัมย์ นอกจากนี้ชุมชนบริเวณแห่งนี้ยังทำการเกษตรแบบอินทรีย์ที่เป็นมิตรต่อสิ่งแวดล้อม ปลอดภัยต่อผู้บริโภค ใครมาเที่ยวที่นี่สามารถอุดหนุนสินค้าเกษตรของชาวบ้านได้เลย            
            """,
        unsafe_allow_html=True
        )


    # Category Section
    st.markdown("## 📂 หมวดหมู่สถานที่ท่องเที่ยว")
    tab1, tab2, tab3, tab4 = st.tabs(["🏞️ ธรรมชาติ", "🏰 สถานที่สำคัญ", "⚽ กีฬา/กิจกรรม", "🍜 อาหาร"])
    
    with tab1:
        st.image("assets/kaokradong.jpg", width=250)
        st.write("- วนอุทยานเขากระโดง\n- สวนลมบุรีรัมย์\n- อ่างเก็บน้ำห้วยจระเข้มาก")
    with tab2:
        st.image("assets/Panomrung.jpg", width=250)
        st.write("- ปราสาทหินเขาพนมรุ้ง\n- ปราสาทเมืองต่ำ\n- พระบรมราชานุสาวรีย์ฯ")
    with tab3:
        st.image("assets/Internation.png", width=250)
        st.write("- สนามช้างอารีน่า\n- International Circuit\n- สนามแข่งรถ")
    with tab4:
        st.image("assets/cafe cat.jpg", width=250)
        st.write("- ลูกชิ้นยืนกิน\n- ตลาดไนท์\n- คาเฟ่บรรยากาศดี")

    # Call to Action
    st.markdown("""
        <div style="text-align:center; margin-top:50px;">
            <h2>🚀 พร้อมวางแผนการเดินทางของคุณหรือยัง?</h2>
            <p>ลองใช้ <b>แบบทดสอบแนะนำแผนเที่ยว</b> เพื่อหา trip ที่เหมาะกับคุณได้เลย!</p>
        </div>
    """, unsafe_allow_html=True)

elif page == "แบบทดสอบแนะนำแผนเที่ยว":
    st.title("🗺️ แบบทดสอบแนะนำแผนเที่ยวของจังหวัดบุรีรัมย์")
    with st.form("trip_form"):
        col1, col2, col3 = st.columns(3)
        with col1:
            budget = st.radio("1. งบประมาณของคุณ", ["< 1000 บาท", "1000 - 3000 บาท", "> 3000 บาท"])
        with col2:
            duration = st.radio("2. จำนวนวันที่เที่ยว", ["1 วัน", "หลายวัน"])
        with col3:
            activity = st.radio("3. ประเภทกิจกรรมที่สนใจ", ["ธรรมชาติ/ฟรี", "สถานที่สำคัญ", "กิจกรรมหรู/พิเศษ"])
        submitted = st.form_submit_button("📌 แสดงแผนเที่ยว")
        
    if submitted:
        dot, places = build_plan(budget, duration, activity)
        st.graphviz_chart(dot)
        st.success("🏖️ สถานที่ที่แนะนำ (อ้างอิงจากความสนใจ):")
        for place in places:
            st.write(f"- {place}")
        st.markdown("*แผนการเดินทางนี้สร้างขึ้นตามความสนใจและกฎความสัมพันธ์ที่พบในข้อมูล*")

elif page == "แดชบอร์ด":
    show_dashboard()

# **อัปเดต:** เพิ่มการจัดการหน้า 'รายงาน'
elif page == "รายงาน":
    show_report()
