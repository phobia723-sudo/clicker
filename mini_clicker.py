import streamlit as st

st.set_page_config(page_title="Мини-кликер", page_icon="🪙", layout="centered")

# Состояние игры хранится в сессии Streamlit
defaults = {
    "coins": 0,
    "per_click": 1,
    "click_cost": 25,
    "auto_level": 0,
    "auto_cost": 100,
}
for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

st.markdown("""
<style>
.stApp { background: #171923; color: #f7fafc; }
h1, h2, h3, p, label { color: #f7fafc !important; }
div.stButton > button {
    width: 100%; border: 0; border-radius: 12px;
    background: #3182ce; color: white; font-weight: 700;
    min-height: 3rem;
}
div.stButton > button:hover { background: #2b6cb0; color: white; }
.coin-box {
    background: #242938; border: 1px solid #39445b;
    border-radius: 16px; padding: 24px; text-align: center;
    margin: 18px 0;
}
.coin-number { font-size: 42px; font-weight: 800; color: #68d391; }
.subtle { color: #a0aec0; }
</style>
""", unsafe_allow_html=True)

st.title("🪙 Мини-кликер")
st.caption("Кликай, копи монеты и покупай улучшения!")

st.markdown(
    f'<div class="coin-box"><div class="subtle">ТВОИ МОНЕТЫ</div>'
    f'<div class="coin-number">{st.session_state.coins:,}</div></div>',
    unsafe_allow_html=True
)

if st.button(f"🖱️ КЛИК!  (+{st.session_state.per_click})", use_container_width=True):
    st.session_state.coins += st.session_state.per_click
    st.rerun()

st.subheader("🛒 Улучшения")
left, right = st.columns(2)

with left:
    st.write("**Сильный клик**")
    st.caption("+1 монета за каждый клик")
    st.write(f"Цена: **{st.session_state.click_cost}** 🪙")
    if st.button("Купить улучшение", key="click_upgrade",
                 disabled=st.session_state.coins < st.session_state.click_cost):
        st.session_state.coins -= st.session_state.click_cost
        st.session_state.per_click += 1
        st.session_state.click_cost = int(st.session_state.click_cost * 1.65)
        st.rerun()

with right:
    st.write("**Автокликер**")
    st.caption(f"+{st.session_state.auto_level + 1} монет за нажатие кнопки сбора")
    st.write(f"Цена: **{st.session_state.auto_cost}** 🪙")
    if st.button("Купить автокликер", key="auto_upgrade",
                 disabled=st.session_state.coins < st.session_state.auto_cost):
        st.session_state.coins -= st.session_state.auto_cost
        st.session_state.auto_level += 1
        st.session_state.auto_cost = int(st.session_state.auto_cost * 1.8)
        st.rerun()

st.divider()
st.write(f"**За клик:** {st.session_state.per_click} 🪙")
st.write(f"**Уровень автокликера:** {st.session_state.auto_level}")

if st.button("🔄 Сбросить прогресс"):
    for key, value in defaults.items():
        st.session_state[key] = value
    st.rerun()

st.caption("Прогресс хранится в течение текущей сессии браузера. При перезапуске сессии он сбрасывается.")
