import json
import random
import string
import os
import streamlit as st
from pathlib import Path

# ─── Page Config ────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="NeoBank",
    page_icon="🏦",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# ─── CSS ────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Mono:wght@400;500&display=swap');

/* ── Global reset ── */
*, *::before, *::after { box-sizing: border-box; }

html, body, [data-testid="stAppViewContainer"] {
    background: #0a0a0f !important;
    color: #e8e3d8 !important;
    font-family: 'Syne', sans-serif !important;
}

/* ── Hide Streamlit chrome ── */
#MainMenu, footer, header { visibility: hidden; }
[data-testid="stToolbar"] { display: none; }
.block-container { padding: 2rem 1rem 4rem !important; max-width: 700px !important; }

/* ── Hero Header ── */
.hero {
    text-align: center;
    padding: 3rem 0 2rem;
    position: relative;
}
.hero-tag {
    display: inline-block;
    font-family: 'DM Mono', monospace;
    font-size: 0.65rem;
    letter-spacing: 0.3em;
    text-transform: uppercase;
    color: #c8a96e;
    border: 1px solid #c8a96e44;
    padding: 4px 14px;
    border-radius: 2px;
    margin-bottom: 1rem;
}
.hero h1 {
    font-size: clamp(2.8rem, 8vw, 5rem);
    font-weight: 800;
    line-height: 0.95;
    letter-spacing: -0.03em;
    margin: 0;
    background: linear-gradient(135deg, #f0e6c8 0%, #c8a96e 50%, #8b6914 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}
.hero-sub {
    font-family: 'DM Mono', monospace;
    font-size: 0.75rem;
    color: #5a5550;
    letter-spacing: 0.1em;
    margin-top: 0.6rem;
}

/* ── Divider ── */
.gold-line {
    width: 60px; height: 2px;
    background: linear-gradient(90deg, transparent, #c8a96e, transparent);
    margin: 1.5rem auto;
}

/* ── Nav pills ── */
.nav-wrap {
    display: flex;
    gap: 8px;
    justify-content: center;
    flex-wrap: wrap;
    margin: 0.5rem 0 2rem;
}
.nav-pill {
    font-family: 'DM Mono', monospace;
    font-size: 0.7rem;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    padding: 8px 18px;
    border-radius: 2px;
    cursor: pointer;
    transition: all 0.2s;
    border: 1px solid #2a2a35;
    background: #12121a;
    color: #5a5570;
}
.nav-pill.active {
    background: #c8a96e15;
    border-color: #c8a96e88;
    color: #c8a96e;
}

/* ── Card ── */
.card {
    background: #12121a;
    border: 1px solid #1e1e2c;
    border-radius: 4px;
    padding: 2rem;
    margin-bottom: 1.5rem;
    position: relative;
    overflow: hidden;
}
.card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 2px;
    background: linear-gradient(90deg, transparent, #c8a96e44, transparent);
}
.card-title {
    font-size: 0.6rem;
    font-family: 'DM Mono', monospace;
    letter-spacing: 0.3em;
    text-transform: uppercase;
    color: #c8a96e;
    margin-bottom: 1.5rem;
}

/* ── Inputs ── */
[data-testid="stTextInput"] > div > div > input,
[data-testid="stNumberInput"] > div > div > input {
    background: #0a0a0f !important;
    border: 1px solid #2a2a35 !important;
    border-radius: 2px !important;
    color: #e8e3d8 !important;
    font-family: 'DM Mono', monospace !important;
    font-size: 0.85rem !important;
    padding: 0.6rem 0.9rem !important;
    transition: border-color 0.2s !important;
}
[data-testid="stTextInput"] > div > div > input:focus,
[data-testid="stNumberInput"] > div > div > input:focus {
    border-color: #c8a96e88 !important;
    box-shadow: 0 0 0 1px #c8a96e22 !important;
}
[data-testid="stTextInput"] label,
[data-testid="stNumberInput"] label,
[data-testid="stSelectbox"] label {
    font-family: 'DM Mono', monospace !important;
    font-size: 0.65rem !important;
    letter-spacing: 0.15em !important;
    text-transform: uppercase !important;
    color: #5a5570 !important;
}

/* ── Selectbox ── */
[data-testid="stSelectbox"] > div > div {
    background: #0a0a0f !important;
    border: 1px solid #2a2a35 !important;
    border-radius: 2px !important;
    color: #e8e3d8 !important;
    font-family: 'DM Mono', monospace !important;
    font-size: 0.85rem !important;
}

/* ── Buttons ── */
.stButton > button {
    background: transparent !important;
    border: 1px solid #c8a96e88 !important;
    border-radius: 2px !important;
    color: #c8a96e !important;
    font-family: 'DM Mono', monospace !important;
    font-size: 0.7rem !important;
    letter-spacing: 0.2em !important;
    text-transform: uppercase !important;
    padding: 0.6rem 1.8rem !important;
    transition: all 0.2s !important;
    width: 100%;
}
.stButton > button:hover {
    background: #c8a96e12 !important;
    border-color: #c8a96e !important;
    box-shadow: 0 0 20px #c8a96e18 !important;
}
.stButton > button:active {
    transform: scale(0.98) !important;
}

/* ── Alerts ── */
[data-testid="stSuccess"] {
    background: #0d1f0d !important;
    border: 1px solid #2d5a2d !important;
    border-radius: 2px !important;
    color: #7bc97b !important;
    font-family: 'DM Mono', monospace !important;
    font-size: 0.8rem !important;
}
[data-testid="stError"] {
    background: #1f0d0d !important;
    border: 1px solid #5a2d2d !important;
    border-radius: 2px !important;
    color: #c97b7b !important;
    font-family: 'DM Mono', monospace !important;
    font-size: 0.8rem !important;
}
[data-testid="stWarning"] {
    background: #1a1506 !important;
    border: 1px solid #5a4a1a !important;
    border-radius: 2px !important;
    color: #c8a96e !important;
    font-family: 'DM Mono', monospace !important;
    font-size: 0.8rem !important;
}
[data-testid="stInfo"] {
    background: #0d1020 !important;
    border: 1px solid #2a3a5a !important;
    border-radius: 2px !important;
    color: #7b9ec9 !important;
    font-family: 'DM Mono', monospace !important;
    font-size: 0.8rem !important;
}

/* ── Balance display ── */
.balance-block {
    text-align: center;
    padding: 1.5rem 0;
}
.balance-label {
    font-family: 'DM Mono', monospace;
    font-size: 0.6rem;
    letter-spacing: 0.3em;
    text-transform: uppercase;
    color: #5a5570;
    margin-bottom: 0.4rem;
}
.balance-amount {
    font-size: 3.2rem;
    font-weight: 800;
    letter-spacing: -0.02em;
    background: linear-gradient(135deg, #f0e6c8, #c8a96e);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}
.balance-currency {
    font-family: 'DM Mono', monospace;
    font-size: 0.75rem;
    color: #5a5570;
    letter-spacing: 0.1em;
}

/* ── Account info chip ── */
.info-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 1rem;
    margin-top: 1rem;
}
.info-item {
    background: #0a0a0f;
    border: 1px solid #1e1e2c;
    border-radius: 2px;
    padding: 0.8rem 1rem;
}
.info-key {
    font-family: 'DM Mono', monospace;
    font-size: 0.55rem;
    letter-spacing: 0.25em;
    text-transform: uppercase;
    color: #5a5570;
    margin-bottom: 0.3rem;
}
.info-val {
    font-family: 'DM Mono', monospace;
    font-size: 0.85rem;
    color: #e8e3d8;
}

/* ── Limit badge ── */
.limit-badge {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    font-family: 'DM Mono', monospace;
    font-size: 0.6rem;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: #5a5570;
    border: 1px solid #1e1e2c;
    padding: 4px 10px;
    border-radius: 2px;
    margin-top: 0.5rem;
}
.limit-dot { color: #c8a96e; }

/* ── Section header ── */
.section-header {
    display: flex;
    align-items: center;
    gap: 12px;
    margin-bottom: 1.5rem;
}
.section-icon {
    width: 32px; height: 32px;
    background: #c8a96e15;
    border: 1px solid #c8a96e44;
    border-radius: 2px;
    display: flex; align-items: center; justify-content: center;
    font-size: 0.9rem;
}
.section-title {
    font-size: 1rem;
    font-weight: 700;
    color: #e8e3d8;
    letter-spacing: -0.01em;
}

/* ── Columns gap fix ── */
[data-testid="column"] { padding: 0 4px !important; }

/* ── Tabs ── */
[data-testid="stTabs"] [role="tablist"] {
    background: #12121a !important;
    border: 1px solid #1e1e2c !important;
    border-radius: 2px !important;
    padding: 4px !important;
    gap: 4px !important;
}
[data-testid="stTabs"] [role="tab"] {
    font-family: 'DM Mono', monospace !important;
    font-size: 0.65rem !important;
    letter-spacing: 0.15em !important;
    text-transform: uppercase !important;
    color: #5a5570 !important;
    border-radius: 1px !important;
    padding: 6px 16px !important;
}
[data-testid="stTabs"] [role="tab"][aria-selected="true"] {
    background: #c8a96e18 !important;
    color: #c8a96e !important;
}
</style>
""", unsafe_allow_html=True)

# ─── Data Layer ─────────────────────────────────────────────────────────────
DATABASE = "neobank_data.json"

def load_data():
    if Path(DATABASE).exists():
        with open(DATABASE) as f:
            return json.loads(f.read())
    return []

def save_data(data):
    with open(DATABASE, 'w') as f:
        f.write(json.dumps(data, indent=2))

def find_user(accno, pin):
    data = load_data()
    matches = [u for u in data if u['accountno'] == accno and u['pin'] == pin]
    return matches[0] if matches else None

def acc_exists(accno):
    data = load_data()
    return any(u['accountno'] == accno for u in data)

def generate_accountno():
    alpha = random.choices(string.ascii_letters, k=8)
    num   = random.choices(string.digits, k=4)
    acc   = alpha + num
    random.shuffle(acc)
    return "".join(acc)

# ─── Header ─────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
    <div class="hero-tag">Secure · Private · Modern</div>
    <h1>NEOBANK</h1>
    <div class="hero-sub">PERSONAL BANKING SYSTEM v2.0</div>
</div>
<div class="gold-line"></div>
""", unsafe_allow_html=True)

# ─── Navigation ─────────────────────────────────────────────────────────────
SECTIONS = {
    "Open Account": "✦",
    "Deposit": "↑",
    "Withdraw": "↓",
    "Update Details": "◈",
    "Close Account": "✕",
}

if "section" not in st.session_state:
    st.session_state.section = "Open Account"

cols = st.columns(len(SECTIONS))
for i, (label, icon) in enumerate(SECTIONS.items()):
    with cols[i]:
        if st.button(f"{icon}  {label}", key=f"nav_{label}"):
            st.session_state.section = label

active = st.session_state.section

# ─── Active indicator ───────────────────────────────────────────────────────
st.markdown(f"""
<div style="text-align:center; font-family:'DM Mono',monospace; font-size:0.6rem;
     letter-spacing:0.3em; text-transform:uppercase; color:#c8a96e; margin-bottom:1.8rem;">
  ── {active} ──
</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# 1. OPEN ACCOUNT
# ─────────────────────────────────────────────────────────────────────────────
if active == "Open Account":
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<div class="card-title">01 / New Account Registration</div>', unsafe_allow_html=True)

    c1, c2 = st.columns(2)
    with c1:
        name   = st.text_input("Full Name", placeholder="John Doe")
        email  = st.text_input("Email Address", placeholder="you@example.com")
        age    = st.number_input("Age", min_value=1, max_value=120, value=18, step=1)
    with c2:
        pin    = st.number_input("4-Digit PIN", min_value=1000, max_value=9999, value=1234, step=1)

    st.markdown('<div class="limit-badge"><span class="limit-dot">◆</span> Minimum age: 12 years &nbsp;|&nbsp; PIN must be 4 digits &nbsp;|&nbsp; Account no. is auto-generated</div>', unsafe_allow_html=True)
    st.markdown('<br>', unsafe_allow_html=True)

    if st.button("OPEN ACCOUNT", key="create_btn"):
        if not name or not email:
            st.error("Name and email are required.")
        elif age < 12:
            st.error("Minimum age to open an account is 12 years.")
        elif len(str(pin)) != 4:
            st.error("PIN must be exactly 4 digits.")
        else:
            accno = generate_accountno()
            data = load_data()
            data.append({
                "name": name,
                "age": int(age),
                "email": email,
                "accountno": accno,
                "pin": int(pin),
                "balance": 0
            })
            save_data(data)
            st.success(f"✓  Account created successfully! Welcome, {name}.")
            st.info(f"Your account number: **{accno}**  ·  Save this — you'll need it to log in.")

    st.markdown('</div>', unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# 2. DEPOSIT
# ─────────────────────────────────────────────────────────────────────────────
elif active == "Deposit":
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<div class="card-title">02 / Deposit Funds</div>', unsafe_allow_html=True)

    c1, c2 = st.columns(2)
    with c1:
        d_accno = st.text_input("Account Number", placeholder="e.g. aB3kRmZx9021", key="d_acc")
    with c2:
        d_pin   = st.number_input("PIN", min_value=0, max_value=9999, value=0, step=1, key="d_pin")

    d_amount = st.number_input("Amount (₹)", min_value=1, max_value=10000, value=500, step=100, key="d_amt")
    st.markdown('<div class="limit-badge"><span class="limit-dot">◆</span> Maximum single deposit: ₹10,000</div>', unsafe_allow_html=True)
    st.markdown('<br>', unsafe_allow_html=True)

    if st.button("DEPOSIT FUNDS", key="deposit_btn"):
        user = find_user(d_accno.strip(), int(d_pin))
        if not user:
            st.error("Invalid account number or PIN.")
        elif d_amount > 10000:
            st.error("Cannot deposit more than ₹10,000 in a single transaction.")
        else:
            data = load_data()
            for u in data:
                if u['accountno'] == d_accno.strip() and u['pin'] == int(d_pin):
                    u['balance'] += int(d_amount)
                    break
            save_data(data)
            new_bal = user['balance'] + int(d_amount)
            st.success(f"✓  ₹{d_amount:,} deposited successfully.")
            st.markdown(f"""
            <div class="balance-block">
                <div class="balance-label">New Balance</div>
                <div class="balance-amount">₹{new_bal:,}</div>
                <div class="balance-currency">INDIAN RUPEE</div>
            </div>""", unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# 3. WITHDRAW
# ─────────────────────────────────────────────────────────────────────────────
elif active == "Withdraw":
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<div class="card-title">03 / Withdraw Funds</div>', unsafe_allow_html=True)

    c1, c2 = st.columns(2)
    with c1:
        w_accno = st.text_input("Account Number", placeholder="e.g. aB3kRmZx9021", key="w_acc")
    with c2:
        w_pin   = st.number_input("PIN", min_value=0, max_value=9999, value=0, step=1, key="w_pin")

    w_amount = st.number_input("Amount (₹)", min_value=1, value=500, step=100, key="w_amt")
    st.markdown('<br>', unsafe_allow_html=True)

    if st.button("WITHDRAW FUNDS", key="withdraw_btn"):
        user = find_user(w_accno.strip(), int(w_pin))
        if not user:
            st.error("Invalid account number or PIN.")
        elif w_amount > user['balance']:
            st.error(f"Insufficient balance. Available: ₹{user['balance']:,}")
        else:
            data = load_data()
            for u in data:
                if u['accountno'] == w_accno.strip() and u['pin'] == int(w_pin):
                    u['balance'] -= int(w_amount)
                    break
            save_data(data)
            new_bal = user['balance'] - int(w_amount)
            st.success(f"✓  ₹{w_amount:,} withdrawn successfully.")
            st.markdown(f"""
            <div class="balance-block">
                <div class="balance-label">Remaining Balance</div>
                <div class="balance-amount">₹{new_bal:,}</div>
                <div class="balance-currency">INDIAN RUPEE</div>
            </div>""", unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# 4. UPDATE DETAILS
# ─────────────────────────────────────────────────────────────────────────────
elif active == "Update Details":
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<div class="card-title">04 / Update Account Details</div>', unsafe_allow_html=True)

    c1, c2 = st.columns(2)
    with c1:
        u_accno = st.text_input("Account Number", placeholder="e.g. aB3kRmZx9021", key="u_acc")
    with c2:
        u_pin   = st.number_input("Current PIN", min_value=0, max_value=9999, value=0, step=1, key="u_pin")

    verified = False
    user = None

    if st.button("VERIFY IDENTITY", key="verify_btn"):
        user = find_user(u_accno.strip(), int(u_pin))
        if not user:
            st.error("Invalid credentials.")
        else:
            st.session_state['verified_user'] = user
            st.success(f"✓  Verified — {user['name']}")

    if 'verified_user' in st.session_state:
        user = st.session_state['verified_user']
        st.markdown('<br>', unsafe_allow_html=True)
        st.markdown(f"""
        <div class="info-grid">
            <div class="info-item">
                <div class="info-key">Current Name</div>
                <div class="info-val">{user['name']}</div>
            </div>
            <div class="info-item">
                <div class="info-key">Current Email</div>
                <div class="info-val">{user['email']}</div>
            </div>
        </div><br>
        """, unsafe_allow_html=True)

        new_name  = st.text_input("New Name (leave blank to keep)", placeholder=user['name'])
        new_email = st.text_input("New Email (leave blank to keep)", placeholder=user['email'])
        new_pin   = st.number_input("New PIN (0 to keep current)", min_value=0, max_value=9999, value=0, step=1)

        st.markdown('<br>', unsafe_allow_html=True)
        if st.button("SAVE CHANGES", key="update_btn"):
            data = load_data()
            for u in data:
                if u['accountno'] == user['accountno'] and u['pin'] == user['pin']:
                    if new_name:  u['name']  = new_name
                    if new_email: u['email'] = new_email
                    if new_pin and len(str(new_pin)) == 4:
                        u['pin'] = int(new_pin)
                    elif new_pin and len(str(new_pin)) != 4:
                        st.error("New PIN must be 4 digits. Other changes saved.")
                    break
            save_data(data)
            del st.session_state['verified_user']
            st.success("✓  Account details updated successfully.")

    st.markdown('</div>', unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# 5. CLOSE ACCOUNT
# ─────────────────────────────────────────────────────────────────────────────
elif active == "Close Account":
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<div class="card-title">05 / Close Account</div>', unsafe_allow_html=True)
    st.warning("⚠  This action is permanent and cannot be undone.")
    st.markdown('<br>', unsafe_allow_html=True)

    c1, c2 = st.columns(2)
    with c1:
        del_accno = st.text_input("Account Number", placeholder="e.g. aB3kRmZx9021", key="del_acc")
    with c2:
        del_pin   = st.number_input("PIN", min_value=0, max_value=9999, value=0, step=1, key="del_pin")

    confirm = st.text_input("Type  DELETE  to confirm closure", placeholder="DELETE")
    st.markdown('<br>', unsafe_allow_html=True)

    if st.button("CLOSE ACCOUNT PERMANENTLY", key="delete_btn"):
        user = find_user(del_accno.strip(), int(del_pin))
        if not user:
            st.error("Invalid account number or PIN.")
        elif confirm.strip().upper() != "DELETE":
            st.error('Please type "DELETE" exactly to confirm.')
        else:
            data = load_data()
            data = [u for u in data if not (u['accountno'] == del_accno.strip() and u['pin'] == int(del_pin))]
            save_data(data)
            st.success(f"✓  Account for {user['name']} has been permanently closed.")

    st.markdown('</div>', unsafe_allow_html=True)

# ─── Footer ─────────────────────────────────────────────────────────────────
st.markdown("""
<div style="text-align:center; margin-top:3rem; padding-top:2rem;
     border-top: 1px solid #1e1e2c;">
    <div style="font-family:'DM Mono',monospace; font-size:0.55rem;
         letter-spacing:0.25em; text-transform:uppercase; color:#2a2a35;">
        NEOBANK SYSTEM &nbsp;·&nbsp; ALL DATA STORED LOCALLY &nbsp;·&nbsp; 2025
    </div>
</div>
""", unsafe_allow_html=True)