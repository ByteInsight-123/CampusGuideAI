"""Look and animations: an animated campus at dusk."""
import html

import streamlit as st

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,800&family=DM+Sans:wght@400;600&display=swap');
.stApp {background:linear-gradient(180deg,#FFF1E8,#F1EDFF 55%,#E8F2FF);}
.stApp p,.stApp button,.stApp textarea {font-family:'DM Sans',sans-serif;}
header[data-testid="stHeader"] {background:transparent;}
.block-container {max-width:1000px; padding-top:3rem;}
[data-testid="stSidebar"] {background:linear-gradient(170deg,#1E1B4B,#4A2568);}
[data-testid="stSidebar"] :is(h2,p,span,small,label) {color:#F6EEFF;}
[data-testid="stSidebar"] :is(button,[data-testid="stFileUploaderDropzone"]) {background:#ffffff1f; border-color:#ffffff55;}
[data-testid="stSidebar"] [data-testid="stAlert"] * {color:#1E1B4B;}
.sky {position:relative; height:390px; overflow:hidden; border-radius:36px 36px 14px 14px; margin-bottom:16px;
  background:linear-gradient(#1E1B4B,#5B2A86 45%,#E0607E 75%,#FFB26B); background-size:100% 130%;
  box-shadow:0 34px 60px -28px #5B2A86; animation:dusk 12s ease-in-out infinite alternate;}
.sky.mini {height:150px;}
.sky h1 {position:absolute; z-index:2; left:36px; top:24px; max-width:56%; margin:0; padding:0; color:#fff;
  font-family:'Fraunces',serif; font-size:clamp(1.8rem,4.4vw,3.3rem); line-height:1.08; animation:rise .9s both;}
.sky svg {position:absolute; left:0; bottom:0; width:100%; height:250px;}
.sky.mini svg {height:120px;}
.win {fill:#FFD76A; animation:glow 4s ease-in-out infinite;}
.star {position:absolute; width:4px; height:4px; border-radius:50%; background:#fff; animation:glow 2.4s infinite;}
.moon {position:absolute; right:9%; top:34px; width:74px; height:74px; border-radius:50%; background:#FFF3C4;
  box-shadow:0 0 50px 14px #FFF3C466; animation:bob 7s ease-in-out infinite;}
.plane {position:absolute; left:-60px; width:40px; height:22px; background:#fff;
  clip-path:polygon(0 0,100% 50%,0 100%,24% 50%); animation:fly 9s linear infinite;}
@keyframes dusk {to {background-position:0 100%}}
@keyframes glow {50% {opacity:.25}}
@keyframes bob {50% {transform:translateY(14px)}}
@keyframes fly {0% {transform:translate(0,0) rotate(8deg)} 50% {transform:translate(560px,-44px) rotate(-10deg)} 100% {transform:translate(1150px,10px) rotate(10deg)}}
@keyframes rise {from {opacity:0; transform:translateY(18px)}}
[data-testid="stChatMessage"] {background:#ffffffd9; border:1px solid #fff; border-radius:24px 24px 24px 6px;
  box-shadow:0 14px 30px -18px #5B2A86; animation:rise .45s both;}
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) {background:#EADFFF; margin-left:14%; border-radius:24px 24px 6px 24px;}
.block-container .stButton button {width:100%; min-height:96px; border:0; border-radius:6px 26px 6px 26px; background:#FFE9A8;
  box-shadow:0 14px 24px -14px #1E1B4B88; transition:transform .25s cubic-bezier(.3,1.7,.5,1);}
[data-testid="stColumn"]:nth-child(1) .stButton button {transform:rotate(-2deg);}
[data-testid="stColumn"]:nth-child(2) .stButton button {background:#FFCBBE; transform:rotate(1.5deg);}
[data-testid="stColumn"]:nth-child(3) .stButton button {background:#C4EBDD; transform:rotate(-1deg);}
.block-container [data-testid="stColumn"] .stButton button:hover {transform:rotate(0) translateY(-9px) scale(1.03);}
[data-testid="stChatInput"] {border-radius:999px; box-shadow:0 14px 34px -12px #5B2A86;}
.dots span {display:inline-block; width:10px; height:10px; margin-right:6px; border-radius:50%; background:#7B3FB0; animation:bounce 1s infinite;}
.dots span:nth-child(2) {animation-delay:.15s} .dots span:nth-child(3) {animation-delay:.3s}
@keyframes bounce {40% {transform:translateY(-8px)}}
.quote {background:#FFF6C9; border-left:4px solid #FFD76A; padding:.6rem .8rem; margin-bottom:.6rem; animation:rise .4s both;}
.quote b {display:block;}
@media (prefers-reduced-motion:reduce) {* {animation:none!important; transition:none!important}}
</style>
"""

DOTS = '<div class="dots" role="status" aria-label="Finding your answer"><span></span><span></span><span></span></div>'

def scene():
    """Campus skyline, stars and paper planes, drawn with code (no image files)."""
    def windows(x, y, cols, rows):
        return "".join(f'<rect class="win" x="{x+c*28}" y="{y+r*32}" width="13" height="18" rx="6" '
                       f'style="animation-delay:-{(c*7+r*5+x)%40/10}s"/>'
                       for c in range(cols) for r in range(rows))
    svg = ('<svg viewBox="0 0 1000 250" preserveAspectRatio="xMidYMax slice">'
           '<path fill="#3B1D5E" d="M0 190Q180 110 380 180T760 160T1000 170V250H0Z"/>'
           '<g fill="#1B1440"><rect x="90" y="130" width="250" height="120"/><path d="M75 130L215 80L355 130Z"/>'
           '<rect x="640" y="140" width="290" height="110"/><rect x="470" y="60" width="80" height="190"/>'
           '<path d="M460 60L510 5L560 60Z"/><path d="M0 225Q250 200 500 228T1000 215V250H0Z"/></g>'
           '<circle cx="510" cy="92" r="22" fill="#FFF3C4"/>'
           '<path d="M510 78V92L521 98" stroke="#1B1440" stroke-width="4" fill="none"/>'
           + windows(112, 145, 8, 2) + windows(662, 156, 9, 2) + windows(490, 135, 2, 3) + '</svg>')
    stars = "".join(f'<i class="star" style="left:{(i*137)%97}%;top:{(i*61)%150}px;animation-delay:-{i%7/3}s"></i>'
                    for i in range(26))
    planes = ('<i class="plane" style="top:175px"></i>'
              '<i class="plane" style="top:120px;animation-delay:-4.5s;scale:.7"></i>')
    return stars + '<i class="moon"></i>' + planes + svg


def header(landing=True):
    title = "Every campus rule, one question away" if landing else "CampusGuide AI"
    st.markdown(CSS, unsafe_allow_html=True)
    st.markdown(f'<div class="sky {"" if landing else "mini"}"><h1>{title}</h1>{scene()}</div>',
                unsafe_allow_html=True)


def show_sources(sources):
    if sources:
        with st.expander("Show the exact text used"):
            for s in sources:
                # escape: PDF text must never run as HTML
                text = html.escape(s["text"]).replace("$", "&#36;")
                st.markdown(f'<div class="quote"><b>[{s["n"]}] {html.escape(s["source"])}, '
                            f'page {s["page"]}</b>{text}</div>', unsafe_allow_html=True)
