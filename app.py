import streamlit as st, cv2, numpy as np
from PIL import Image
st.title("07 — Deteksi Perubahan/Kekosongan Rak")
r=st.file_uploader("Foto rak referensi",type=["jpg","jpeg","png"],key="r"); c=st.file_uploader("Foto rak sekarang",type=["jpg","jpeg","png"],key="c"); th=st.slider("Threshold",5,100,35)
if r and c:
 a=np.array(Image.open(r).convert("RGB")); b=np.array(Image.open(c).convert("RGB")); h=min(a.shape[0],b.shape[0]); w=min(a.shape[1],b.shape[1]); a=cv2.resize(a,(w,h)); b=cv2.resize(b,(w,h))
 m=cv2.threshold(cv2.cvtColor(cv2.absdiff(a,b),cv2.COLOR_RGB2GRAY),th,255,cv2.THRESH_BINARY)[1]
 x,y=st.columns(2); x.image(a,caption="Referensi"); y.image(b,caption="Saat ini"); st.image(m,caption="Area berubah")
 st.metric("Piksel berubah",f"{100*np.mean(m>0):.1f}%")
 st.caption("Perubahan bukan otomatis kekosongan; pencahayaan, sudut, dan pergeseran kamera menimbulkan alarm palsu.")
