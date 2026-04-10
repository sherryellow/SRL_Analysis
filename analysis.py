import pandas as pd
import numpy as np
import pingouin as pg
import plotly.express as px
import os
from datetime import datetime
import warnings

# =========================
# 1. 基礎設定與工具
# =========================
# 修改為妳的檔名
DEFAULT_CSV_PATH = "data_all.csv" 
RESULTS_DIR = "results"
warnings.filterwarnings("ignore")

def log(msg: str):
    ts = datetime.now().strftime("%H:%M:%S")
    print(f"[{ts}] {msg}")

def ensure_dirs():
    """建立產出用的資料夾結構"""
    os.makedirs(f"{RESULTS_DIR}/plots", exist_ok=True)
    os.makedirs(f"{RESULTS_DIR}/stats", exist_ok=True)

# =========================
# 2. 資料前處理 (移除反向題，計算平均分)
# =========================
def preprocess_data(df):
    log("正在清理資料格式與計算量表平均分...")
    
    # 自動刪除標題前後的空白
    df.columns = df.columns.str.strip()
    
    # 定義需要計算平均分的量表與題數
    scale_configs = {
        'CLQ_Pre': 7, 'CLQ_Post': 7,
        'MAI_Pre': 15, 'MAI_Post': 15,
        'SE_Pre': 16, 'SE_Post': 16
    }
    
    for prefix, count in scale_configs.items():
        cols = [f"{prefix}_{i:02d}" for i in range(1, count + 1)]
        if all(c in df.columns for c in cols):
            # 計算平均分 (對齊助教要求之 M 值)
            df[f'{prefix}_Avg'] = df[cols].mean(axis=1)
            
    return df

# =========================
# 3. 統計分析邏輯 (ANCOVA, T-Test, ICC)
# =========================
def run_ancova(df, target_name, dv_col, covar_col):
    """執行共變數分析 (ANCOVA) 並繪圖"""
    log(f"執行 {target_name} 的 ANCOVA (排除前測差異)...")
    try:
        res = pg.ancova(data=df, dv=dv_col, covar=covar_col, between='Group')
        res.to_csv(f"{RESULTS_DIR}/stats/ancova_{target_name.lower()}.csv")
        print(f"\n--- {target_name} ANCOVA Result ---")
        print(res.round(4))
        
        # 視覺化
        fig = px.scatter(df, x=covar_col, y=dv_col, color='Group', trendline='ols',
                         title=f"{target_name} 效果分析 (ANCOVA)",
                         labels={'Group': '組別', dv_col: '後測分數', covar_col: '前測分數'})
        fig.write_html(f"{RESULTS_DIR}/plots/ancova_{target_name.lower()}.html")
    except Exception as e:
        log(f"⚠️ {target_name} ANCOVA 執行失敗: {e}")

def run_ttest(df, target_name, dv_col):
    """執行獨立樣本 t 檢定並繪圖"""
    log(f"執行 {target_name} 的組別差異檢定 (t-test)...")
    try:
        # 修正：改用字串過濾組別
        g_exp = df[df['Group'] == '實驗組'][dv_col]
        g_ctrl = df[df['Group'] == '對照組'][dv_col]
        
        res = pg.ttest(g_exp, g_ctrl)
        res.to_csv(f"{RESULTS_DIR}/stats/ttest_{target_name.lower()}.csv")
        print(f"\n--- {target_name} t-test Result ---")
        print(res.round(4))
        
        # 視覺化
        fig = px.box(df, x='Group', y=dv_col, color='Group', points="all",
                    title=f"{target_name} 組別平均值比較",
                    labels={'Group': '組別', dv_col: '平均分數'})
        fig.write_html(f"{RESULTS_DIR}/plots/ttest_{target_name.lower()}.html")
    except Exception as e:
        log(f"⚠️ {target_name} t-test 執行失敗: {e}")

def run_icc_custom(df, target_name, rater_a_col, rater_b_col):
    """執行評分者間信度分析 (ICC)"""
    log(f"執行 {target_name} 作品評分者間信度 (ICC)...")
    try:
        icc_df = df[['ID', rater_a_col, rater_b_col]].melt(id_vars='ID', var_name='Rater', value_name='Score')
        res = pg.intraclass_corr(data=icc_df, targets='ID', raters='Rater', ratings='Score').set_index('Type')
        res.to_csv(f"{RESULTS_DIR}/stats/icc_{target_name.lower()}.csv")
        print(f"\n--- {target_name} ICC Result ---")
        print(res.round(4))
    except Exception as e:
        log(f"⚠️ {target_name} ICC 分析失敗: {e}")

# =========================
# 4. 主執行流程
# =========================
def main():
    ensure_dirs()
    log("🚀 開始執行研究數據分析...")
    
    if not os.path.exists(DEFAULT_CSV_PATH):
        log(f"❌ 找不到檔案: {DEFAULT_CSV_PATH}")
        return

    # 讀取 CSV
    df = pd.read_csv(DEFAULT_CSV_PATH)
    
    # 資料前處理
    df = preprocess_data(df)

    # 第一階段：ANCOVA (分析知識與自我效能)
    # 使用 K_Post 與 K_Pre
    run_ancova(df, "Knowledge", "K_Post", "K_Pre")
    # 使用 SE_Post_Avg 與 SE_Pre_Avg
    run_ancova(df, "Self_Efficacy", "SE_Post_Avg", "SE_Pre_Avg")

    # 第二階段：t-test (分析認知負荷與後設認知)
    run_ttest(df, "Cognitive_Load", "CLQ_Post_Avg")
    run_ttest(df, "Metacognition", "MAI_Post_Avg")

    # 第三階段：信度分析 (CPAM 作品評量)
    run_icc_custom(df, "StreetLight", "SL_RaterA_Total", "SL_RaterB_Total")
    run_icc_custom(df, "TrashCan", "TC_RaterA_Total", "TC_RaterB_Total")

    log(f"🎉 分析完成！所有結果已儲存至 '{RESULTS_DIR}' 資料夾。")

if __name__ == "__main__":
    main()