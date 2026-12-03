import streamlit as st
import re
import numpy as np
from PIL import Image
import engine as e

st.set_page_config(page_title='MacroLens | Financial Intelligence', layout='wide', page_icon='📈')
st.markdown("""
<style>
.block-container {
    max-width:1280px;
    padding-top:5rem !important;
}
.hero {
    background:linear-gradient(120deg,#20372b,#151c18);
    border:1px solid #344139;
    border-radius:22px;
    padding:36px;
    margin-bottom:20px;
    display:flex;
    align-items:center;
    gap:24px;
    flex-wrap:wrap;
}
.hero h1 {
    font-size:clamp(32px,4vw,54px);
    color:#f4f4ef;
    letter-spacing:-2px;
}
.hero p {
    color:#a4c5a5;
}
.eyebrow {
    color:#d4b477;
    font-size:12px;
    letter-spacing:2px;
}
.ml-brand {
    font-size:24px;
    font-weight:800;
    color:#a4c5a5;
    margin-bottom:20px;
}
.ml-features {
    display:grid;
    grid-template-columns:repeat(auto-fit,minmax(180px,1fr));
    gap:14px;
    margin-bottom:24px;
}
.ml-card {
    background:#19231d;
    border:1px solid #344139;
    border-radius:14px;
    padding:20px;
    transition:all .2s;
}
.ml-card:hover {
    transform:translateY(-4px);
    border-color:#a4c5a5;
}
.ml-card h4 {
    color:#d4b477;
}
.ml-card p {
    color:#a4c5a5;
    font-size:14px;
}
[data-testid="stMetric"] {
    background:#19231d;
    border:1px solid #344139;
    border-radius:12px;
    padding:16px;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="ml-brand">
    ◈ MacroLens. / V2.0
</div>
<div class="hero">
<div style="flex:1;min-width:240px">
<span class="eyebrow">CANADIAN MARKET INTELLIGENCE</span>
<h1>See beyond the numbers.</h1>
<p>Understand markets through data, language and intelligent analytics.</p>
</div>
<div style="flex:1;min-width:240px">
<svg viewBox="0 0 400 220" xmlns="http://www.w3.org/2000/svg">
<g stroke="#344139">
<path d="M0 50 H400 M0 100 H400 M0 150 H400 M0 200 H400"/>
<path d="M80 0 V220 M160 0 V220 M240 0 V220 M320 0 V220"/>
</g>
<g stroke="#a4c5a5" fill="#a4c5a5">
<path d="M40 130 V200 M120 100 V175 M200 65 V140 M280 35 V110 M360 5 V80"/>
<rect x="30" y="145" width="20" height="35"/>
<rect x="110" y="115" width="20" height="35"/>
<rect x="190" y="80" width="20" height="35"/>
<rect x="270" y="50" width="20" height="35"/>
<rect x="350" y="20" width="20" height="35"/>
</g>
<g stroke="#d4b477" fill="#d4b477">
<path d="M80 120 V190 M160 90 V160 M240 55 V125 M320 25 V95"/>
<rect x="70" y="135" width="20" height="30"/>
<rect x="150" y="105" width="20" height="30"/>
<rect x="230" y="70" width="20" height="30"/>
<rect x="310" y="40" width="20" height="30"/>
</g>
<text x="390" y="215" text-anchor="end" fill="#a4c5a5" font-size="10">ILLUSTRATIVE MARKET GRAPHIC</text>
</svg>
</div>
</div>
<div class="ml-features">
<div class="ml-card"><h4>01 / Predictive AI</h4><p>Market forecasting and risk analytics.</p></div>
<div class="ml-card"><h4>02 / Financial NLP</h4><p>Intelligent financial sentiment analysis.</p></div>
<div class="ml-card"><h4>03 / Chart Vision</h4><p>Computer vision for financial charts.</p></div>
<div class="ml-card"><h4>04 / System Health</h4><p>Data freshness and system monitoring.</p></div>
</div>
""", unsafe_allow_html=True)
st.caption('Research only. Market data may be delayed. Forecasts are uncertain and are not investment advice.')
page=st.radio('Workspace',['Market Overview','Financial Sentiment','Chart Laboratory','System Health','Methodology'],horizontal=True,label_visibility='collapsed')

# Keep results available across interface reruns within each visitor session.
if page=='Market Overview':
    st.subheader('Market intelligence')
    with st.form('market'):
        a,b,c=st.columns(3)
        ticker=a.text_input('Listing symbol','RY.TO',max_chars=20,help='TSX: .TO · TSXV: .V')
        period=b.selectbox('Historical window',['3mo','6mo','1y','2y'],index=1)
        h=c.radio('Forecast sessions',[1,5,30],index=1,horizontal=True)
        submitted=st.form_submit_button('Run market analysis',type='primary',use_container_width=True)
    if submitted:
        with st.spinner('Retrieving market data and evaluating models…'):
            st.session_state.market_result=e.forecast(ticker,period,h)
            st.session_state.market_label=f'{ticker.upper()} · {period} · {h} sessions'
    if 'market_result' in st.session_state:
        summary,chart,metrics=st.session_state.market_result
        if chart is None: st.error(summary)
        else:
            st.caption(st.session_state.market_label)
            # Match the exact labels returned by the original forecasting engine.
            for col,label,pattern in zip(st.columns(4),['Forecast endpoint','Historical volatility','Maximum drawdown','Buy & hold return'],[r'Forecast endpoint:\s*([^\n]+)',r'Annualized historical volatility:\s*([^\n]+)',r'Maximum drawdown:\s*([^\n]+)',r'Buy-and-hold return:\s*([^\s]+)']):
                match=re.search(pattern,summary,re.I)
                col.metric(label,match.group(1).strip() if match else 'N/A')
            chart.update_layout(paper_bgcolor='#151c18',plot_bgcolor='#151c18',height=450,legend=dict(orientation='h',y=1.12))
            st.plotly_chart(chart,use_container_width=True)
            st.subheader('Out-of-sample model comparison')
            if metrics.empty: st.warning('Insufficient evaluation origins for this horizon.')
            else: st.dataframe(metrics.round(4),hide_index=True,use_container_width=True)
            with st.expander('Data freshness, risk and evaluation details',expanded=True): st.text(summary)
    st.caption('Expanding-window evaluation on the final 20% of observations. Approximate intervals are not calibrated.')
elif page=='Financial Sentiment':
    st.subheader('Financial language intelligence')
    st.write('FinBERT classifies financial text as positive, neutral or negative.')
    text=st.text_area('Financial headline or excerpt',max_chars=6000,height=150)
    if st.button('Analyze financial sentiment',type='primary'):
        with st.spinner('Running FinBERT (first load may take time)…'):
            result=e.sentiment(text)
        match=re.search(r'(POSITIVE|NEGATIVE|NEUTRAL)\s*\|\s*Model score:\s*([\d.]+)%',result,re.I)
        if match:
            st.metric('Sentiment classification',match.group(1).upper())
            st.progress(min(1,float(match.group(2))/100),text=f'Model score: {match.group(2)}%')
        st.write(result)
    st.caption('Model scores are not calibrated probabilities of future stock movements. Do not enter confidential text.')
elif page=='Chart Laboratory':
    st.subheader('Financial chart inspection')
    upload=st.file_uploader('Upload a financial chart',type=['png','jpg','jpeg'])
    if upload and st.button('Inspect financial chart',type='primary'):
        try:
            if upload.size>10*1024*1024: raise ValueError('Image exceeds 10 MB.')
            im=Image.open(upload)
            if im.width*im.height>12_000_000: raise ValueError('Image exceeds 12 megapixels.')
            img=np.array(im.convert('RGB'))
            out,msg=e.vision(img)
            if out is None: st.error('Image processing failed.')
            else:
                a,b=st.columns(2); a.image(img,caption='Original chart'); b.image(out,caption='Detected visual features'); st.text(msg)
        except Exception: st.error('Unable to process this image. Try a smaller valid image.')
    st.caption('Experimental edge and line detection, not validated financial pattern recognition.')
elif page=='System Health':
    st.subheader('System observability')
    st.write('Public demonstration of aggregate database health. Internal logs and individual run records are not exposed.')
    if st.button('Load system records',type='primary'):
        import sqlite3
        with sqlite3.connect(e.DB) as c:
            row=c.execute('SELECT COUNT(DISTINCT ticker),COUNT(*),MAX(day),MAX(fetched) FROM prices').fetchone()
            runs=c.execute('SELECT COUNT(*) FROM runs').fetchone()[0]
        a,b,d=st.columns(3); a.metric('Stored symbols',row[0]); b.metric('Market observations',row[1]); d.metric('Forecast runs',runs)
        st.write('Latest stored trading date:',row[2] or 'None'); st.write('Latest fetch (UTC):',row[3] or 'None')
    st.caption('Market analysis refreshes the requested symbol. Bulk refresh and raw audit logs are disabled in the public interface. Local storage may reset on hosting restarts.')
else:
    st.subheader('Responsible financial intelligence')
    st.write('MacroLens is an Integrated Artificial Intelligence capstone project at SAIT.')
    st.table({'Module':['Predictive Analytics','Financial NLP','Computer Vision','AI Maintenance','Market data'],'Technology':['Holt Linear Trend','FinBERT','OpenCV','SQLite and event logging','Yahoo Finance via yfinance']})
    st.markdown('''- **Transparency:** source, timestamps and cache status.
- **Reproducibility:** model parameters, data hashes and evaluation metrics stored locally.
- **Evaluation:** chronological testing and persistence baseline.
- **Uncertainty:** approximate prediction intervals, not calibrated.
- **Privacy:** do not upload confidential information.
- **Limitations:** no automated trading, guaranteed returns or unattended scheduler.''')
st.divider()
st.caption('MacroLens / V2.0 · Developed by Abhishek Kumar · SAIT · Capstone 2026')
