import streamlit as st
from datetime import datetime

# 年号のデータ
ERA_DATA = {
    "明治": {"start": 1868, "end": 1912},
    "大正": {"start": 1912, "end": 1926},
    "昭和": {"start": 1926, "end": 1989},
    "平成": {"start": 1989, "end": 2019},
    "令和": {"start": 2019, "end": 2100}  # 令和は将来まで対応
}

def wareki_to_seireki(era, year):
    """和暦から西暦に変換"""
    if era not in ERA_DATA:
        return None
    
    era_start = ERA_DATA[era]["start"]
    era_end = ERA_DATA[era]["end"]
    
    if year == 1:  # 元年
        seireki_year = era_start
    else:
        seireki_year = era_start + year - 1
    
    # 範囲チェック
    if seireki_year < era_start or seireki_year > era_end:
        return None
    
    return seireki_year

def seireki_to_wareki(seireki_year):
    """西暦から和暦に変換"""
    for era, data in ERA_DATA.items():
        if data["start"] <= seireki_year <= data["end"]:
            wareki_year = seireki_year - data["start"] + 1
            return era, wareki_year
    return None, None

def main():
    # ページ設定（ブラウザタブのタイトルを設定）
    st.set_page_config(
        page_title="和暦・西暦変換アプリ",
        page_icon="📅",
        layout="wide"
    )
    
    st.title("和暦・西暦変換アプリ")
    st.markdown("---")
    
    # タブで機能を分ける
    tab1, tab2 = st.tabs(["和暦→西暦", "西暦→和暦"])
    
    with tab1:
        st.header("和暦から西暦への変換")
        
        col1, col2 = st.columns(2)
        
        with col1:
            era = st.selectbox(
                "年号を選択してください",
                ["明治", "大正", "昭和", "平成", "令和"],
                key="era_select"
            )
        
        with col2:
            year = st.number_input(
                "年を入力してください",
                min_value=1,
                max_value=100,
                value=1,
                key="wareki_year"
            )
        
        if st.button("変換", key="wareki_convert"):
            result = wareki_to_seireki(era, year)
            if result:
                year_display = "元年" if year == 1 else f"{year}年"
                st.success(f"{era}{year_display} → 西暦{result}年")
                
                # 現在の年との比較
                current_year = datetime.now().year
                diff = current_year - result
                if diff > 0:
                    st.info(f"現在から{diff}年前です")
                elif diff < 0:
                    st.info(f"現在から{abs(diff)}年後です")
                else:
                    st.info("今年です")
            else:
                st.error("入力された年は存在しません。正しい範囲の年を入力してください。")
    
    with tab2:
        st.header("西暦から和暦への変換")
        
        current_year = datetime.now().year
        seireki_year = st.number_input(
            "西暦年を入力してください",
            min_value=1868,
            max_value=2100,
            value=current_year,
            key="seireki_year"
        )
        
        if st.button("変換", key="seireki_convert"):
            era, wareki_year = seireki_to_wareki(seireki_year)
            if era and wareki_year:
                year_display = "元年" if wareki_year == 1 else f"{wareki_year}年"
                st.success(f"西暦{seireki_year}年 → {era}{year_display}")
                
                # 年号の期間情報を表示
                era_info = ERA_DATA[era]
                st.info(f"{era}は{era_info['start']}年〜{era_info['end']}年です")
            else:
                st.error("対応していない年です。明治元年（1868年）以降の年を入力してください。")
    
    # サイドバーに年号一覧を表示
    st.sidebar.header("年号一覧")
    for era, data in ERA_DATA.items():
        end_text = f"{data['end']}年" if era != "令和" else "現在"
        st.sidebar.write(f"**{era}**: {data['start']}年〜{end_text}")
    
    st.sidebar.markdown("---")
    st.sidebar.markdown("**使い方**")
    st.sidebar.markdown("- 和暦→西暦タブ: 年号と年を選択して変換")
    st.sidebar.markdown("- 西暦→和暦タブ: 西暦年を入力して変換")
    st.sidebar.markdown("- 元年は1年として入力してください")

if __name__ == "__main__":
    main()
