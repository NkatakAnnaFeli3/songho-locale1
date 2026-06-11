import streamlit as st

# Configuration de la page
st.set_page_config(page_title="Jeu de Songo", layout="centered")

# --- CSS pour le style ---
st.markdown("""
    <style>
    .stApp { background-color: #2e7d32; } /* Fond vert forêt */
    .plateau { 
        background-color: #5d4037; padding: 20px; border-radius: 15px; 
        display: grid; grid-template-columns: repeat(7, 1fr); gap: 10px;
    }
    .case { 
        background-color: #d7ccc8; height: 70px; display: flex; 
        align-items: center; justify-content: center; font-size: 20px; 
        font-weight: bold; border-radius: 50%; color: #3e2723;
        border: 4px solid #3e2723;
    }
    </style>
""", unsafe_allow_html=True)

# --- Logique du jeu ---
if 'board' not in st.session_state:
    st.session_state.board = [4] * 14

st.title("🪑 Jeu de Songo")

# Affichage du plateau
st.markdown('<div class="plateau">', unsafe_allow_html=True)
cols = st.columns(7)

for i in range(14):
    # On utilise st.button pour chaque case
    # Le bouton affiche le nombre de graines
    if i < 7:
        if cols[i].button(f"{st.session_state.board[i]}", key=f"c{i}"):
            # Action quand on clique : ajouter une graine (exemple)
            st.session_state.board[i] += 1
            st.rerun()
    else:
        # Ligne du bas (indices 7 à 13)
        if cols[i-7].button(f"{st.session_state.board[i]}", key=f"c{i}"):
            st.session_state.board[i] += 1
            st.rerun()
st.markdown("""
<style>
  @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700&display=swap');
  html, body, [class*="css"] { font-family: 'Poppins', sans-serif; }
  .stApp { background: #1a5c2a; min-height: 100vh; }
  #MainMenu, footer, header { visibility: hidden; }

  .game-header {
    background: rgba(0,0,0,0.45);
    border-radius: 14px;
    padding: 13px 22px;
    display: flex; justify-content: space-between; align-items: center;
    margin-bottom: 14px;
    border: 1px solid rgba(255,255,255,0.12);
  }
  .game-header h1 { color: #f0e68c; font-size: 26px; font-weight: 700; letter-spacing: 3px; margin:0; }
  .game-header .sub { color: #a8d5b0; font-size: 11px; margin-top:3px; }
  .game-header .author { color: #f0e68c; font-size: 13px; font-weight:700; text-align:right; }
  .game-header .univ   { color: #a8d5b0; font-size: 10px; text-align:right; margin-top:3px; }

  .stat-row { display:flex; gap:10px; margin-bottom:12px; }
  .stat-card {
    background: rgba(0,0,0,0.32); border-radius:10px;
    padding: 9px 14px; text-align:center;
    border: 1px solid rgba(255,255,255,0.12); flex:1;
  }
  .stat-label { color:#a8d5b0; font-size:10px; text-transform:uppercase; letter-spacing:0.5px; }
  .stat-value { color:#f0e68c; font-size:20px; font-weight:700; margin-top:3px; }

  .turn-box {
    background: rgba(0,0,0,0.32);
    border: 1px solid rgba(240,230,140,0.4);
    border-radius: 10px; padding:10px;
    text-align:center; color:#f0e68c;
    font-size:14px; font-weight:600; margin-bottom:12px;
  }

  /* PLATEAU BOIS */
  .board-outer {
    background: linear-gradient(160deg, #5c3317 0%, #7a4520 40%, #6b3a18 100%);
    border-radius: 22px;
    padding: 14px 12px;
    border: 4px solid #3d2008;
    box-shadow: 0 6px 28px rgba(0,0,0,0.55), inset 0 1px 0 rgba(255,220,120,0.15);
  }
  .board-inner {
    background: linear-gradient(160deg, #4a2a10 0%, #6b3a18 50%, #4a2a10 100%);
    border-radius: 16px;
    padding: 12px 10px;
    border: 2px solid #3d2008;
  }
  .board-lbl {
    text-align:center; color:#d4a96a;
    font-size:10px; letter-spacing:0.5px;
    margin-bottom:8px; font-weight:600;
    text-transform: uppercase;
  }
  .sep-line {
    text-align:center;
    color: rgba(212,169,106,0.4);
    font-size:11px; padding:5px 0;
    letter-spacing:2px;
  }

  /* CASE BOIS */
  .pit-wrap {
    background: linear-gradient(145deg, #7a4520 0%, #9a5828 50%, #7a4520 100%);
    border-radius: 50%;
    width: 80px; height: 80px;
    display: flex; flex-direction:column;
    align-items:center; justify-content:center;
    border: 3px solid #3d2008;
    box-shadow: inset 0 3px 8px rgba(0,0,0,0.5), 0 2px 6px rgba(0,0,0,0.4);
    margin: 0 auto; position:relative;
  }
  .pit-wrap.active-pit {
    border-color: #f0e68c;
    box-shadow: inset 0 3px 8px rgba(0,0,0,0.5), 0 0 12px rgba(240,230,140,0.5);
  }
  .pit-wrap.inactive-pit { opacity: 0.55; }

  .pit-lbl {
    color: #d4a96a; font-size: 9px;
    font-weight:700; letter-spacing:0.5px;
    margin-bottom:2px;
  }
  .pit-count { color:#fff; font-size:16px; font-weight:700; line-height:1; }

  /* BOULES DE SONGHO */
  .seeds-grid {
    display:flex; flex-wrap:wrap;
    gap: 2px; justify-content:center;
    max-width:56px; margin-bottom:2px;
  }
  .seed-ball {
    width: 9px; height: 9px;
    border-radius: 50%;
    background: radial-gradient(circle at 35% 35%, #f5deb3, #c8922a 60%, #8b5e1a);
    border: 1px solid #5c3a0f;
    box-shadow: 0 1px 2px rgba(0,0,0,0.5);
    flex-shrink:0;
  }

  /* RESERVES */
  .store-outer {
    background: linear-gradient(160deg, #5c3317 0%, #7a4520 40%, #6b3a18 100%);
    border-radius: 16px;
    padding: 10px 8px;
    border: 4px solid #3d2008;
    box-shadow: 0 4px 16px rgba(0,0,0,0.5), inset 0 1px 0 rgba(255,220,120,0.1);
    height: 100%;
    display:flex; flex-direction:column; align-items:center; justify-content:center; gap:6px;
  }
  .store-outer.active-store { border-color: #f0e68c; box-shadow: 0 4px 16px rgba(0,0,0,0.5), 0 0 14px rgba(240,230,140,0.4); }
  .store-lbl  { color:#d4a96a; font-size:10px; font-weight:700; text-transform:uppercase; letter-spacing:0.5px; }
  .store-num  { color:#f0e68c; font-size:32px; font-weight:700; }
  .store-seed { color:#d4a96a; font-size:9px; }
  .store-dots { display:flex; flex-wrap:wrap; gap:3px; justify-content:center; max-width:60px; margin-top:4px; }

  /* LOG */
  .log-box {
    background: rgba(0,0,0,0.30); border-radius:10px;
    padding:10px 14px; border:1px solid rgba(255,255,255,0.1); min-height:110px;
  }
  .log-title { color:#a8d5b0; font-size:10px; text-transform:uppercase; letter-spacing:0.5px; margin-bottom:7px; }
  .log-text  { color:#e8f5e9; font-size:12px; line-height:1.6; }
  .hist-item { color:#a8d5b0; font-size:11px; line-height:1.9; }

  /* WIN */
  .win-banner {
    background: linear-gradient(135deg,#1a5c2a,#2d8a40);
    border: 3px solid #f0e68c; border-radius:18px;
    padding:32px 28px; text-align:center; margin:12px 0;
    box-shadow: 0 8px 32px rgba(0,0,0,0.5);
  }
  .win-trophy { font-size:64px; }
  .win-title  { color:#f0e68c; font-size:28px; font-weight:700; margin:10px 0 6px; }
  .win-sub    { color:#a8d5b0; font-size:14px; line-height:1.7; }
  .win-scores { display:flex; justify-content:center; gap:32px; margin:18px 0; }
  .win-score-item .ws-lbl { color:#a8d5b0; font-size:11px; }
  .win-score-item .ws-val { color:#f0e68c; font-size:36px; font-weight:700; }
  .win-time { color:#a8d5b0; font-size:12px; margin-top:6px; }

  div.stButton > button {
    background: rgba(0,0,0,0.38) !important;
    border: 1px solid rgba(255,255,255,0.28) !important;
    color: #f0e68c !important;
    border-radius: 8px !important;
    font-family: 'Poppins', sans-serif !important;
    font-weight: 600 !important;
    width: 100% !important;
  }
  div.stButton > button:hover {
    background: rgba(0,0,0,0.6) !important;
    border-color: #f0e68c !important;
  }
</style>
""", unsafe_allow_html=True)

# ── SESSION STATE ─────────────────────────────────────────────────────────────
def init_state():
    if "pits" not in st.session_state:
        st.session_state.pits         = [7] * 7   # 14 boules par case
        st.session_state.store_sud    = 0
        st.session_state.store_nord   = 0
        st.session_state.current      = "sud"
        st.session_state.tour         = 1
        st.session_state.history      = []
        st.session_state.last_move    = "—"
        st.session_state.game_over    = False
        st.session_state.start_time   = time.time()
        st.session_state.elapsed      = 0
        st.session_state.winner_msg   = ""
        st.session_state.winner_emoji = "🏆"
        st.session_state.winner_title = ""

init_state()

SUD_IDX  = [6, 7, 8, 9, 10, 11]
NORD_IDX = [5, 4, 3, 2, 1, 0]

def pit_label(i):
    return f"N{6-i}" if i < 6 else f"S{i-5}"

def format_time(sec):
    m = int(sec) // 60; s = int(sec) % 60
    return f"{m:02d}:{s:02d}"

def seeds_html(count, size=9):
    shown = min(count, 16)
    dots = "".join([f'<div class="seed-ball" style="width:{size}px;height:{size}px;"></div>'] * shown)
    extra = f'<div style="color:#f0e68c;font-size:8px;font-weight:700;">+{count-16}</div>' if count > 16 else ""
    return f'<div class="seeds-grid">{dots}{extra}</div>'

def make_move(pit_idx):
    s = st.session_state
    if s.game_over: return
    player = s.current
    seeds  = s.pits[pit_idx]
    if seeds == 0: return

    s.pits[pit_idx] = 0
    idx = pit_idx; captured = 0

    while seeds > 0:
        idx = (idx + 1) % 12
        if player == "sud"  and idx == 6:  s.store_sud  += 1; seeds -= 1
        if seeds == 0: break
        if player == "nord" and idx == 0:  s.store_nord += 1; seeds -= 1
        if seeds == 0: break
        s.pits[idx] += 1
        seeds -= 1

    last = idx
    if s.pits[last] in (2, 3):
        on_nord = last < 6; on_sud = last >= 6
        if (player == "sud" and on_nord) or (player == "nord" and on_sud):
            captured = s.pits[last]; s.pits[last] = 0
            if player == "sud": s.store_sud  += captured
            else:               s.store_nord += captured

    name = "Sud (J1)" if player == "sud" else "Nord (J2)"
    msg  = (f"{name} joue {pit_label(pit_idx)}, "
            f"dernière en {pit_label(last)}, "
            + (f"capture {captured}." if captured else "aucune capture."))
    s.last_move = msg
    s.history.insert(0, f"Tour {s.tour} : {msg}")
    if len(s.history) > 7: s.history.pop()

    # check end
    if all(s.pits[i] == 0 for i in SUD_IDX) or all(s.pits[i] == 0 for i in NORD_IDX):
        for i in SUD_IDX:  s.store_sud  += s.pits[i]; s.pits[i] = 0
        for i in NORD_IDX: s.store_nord += s.pits[i]; s.pits[i] = 0
        s.game_over = True; s.elapsed = time.time() - s.start_time
        if s.store_sud > s.store_nord:
            s.winner_emoji = "🏆"; s.winner_title = "Félicitations !"
            s.winner_msg = f"Bravo au joueur Sud (J1) qui remporte la partie avec {s.store_sud} graines !"
        elif s.store_nord > s.store_sud:
            s.winner_emoji = "🏆"; s.winner_title = "Félicitations !"
            s.winner_msg = f"Bravo au joueur Nord (J2) qui remporte la partie avec {s.store_nord} graines !"
        else:
            s.winner_emoji = "🤝"; s.winner_title = "Égalité !"
            s.winner_msg = f"Les deux joueurs terminent à {s.store_sud} graines chacun. Belle partie !"
        return

    s.current = "nord" if player == "sud" else "sud"
    s.tour   += 1

def reset_game():
    for k in ["pits","store_sud","store_nord","current","tour","history",
              "last_move","game_over","start_time","elapsed",
              "winner_msg","winner_emoji","winner_title"]:
        if k in st.session_state: del st.session_state[k]
    init_state()

# ── RENDER ────────────────────────────────────────────────────────────────────
s = st.session_state
elapsed = s.elapsed if s.game_over else time.time() - s.start_time

# HEADER
st.markdown(f"""
<div class="game-header">
  <div>
    <h1>🌱 SONGHO</h1>
    <div class="sub">Matricule : <strong>24G2913</strong> &nbsp;|&nbsp; Version 2 Distante</div>
  </div>
  <div>
    <div class="author">NKATAK BONG ANNA FELIX</div>
    <div class="univ">Université de Yaoundé 1 &nbsp;|&nbsp; Licence 2 – Cameroun</div>
  </div>
</div>
""", unsafe_allow_html=True)

# STATS
player_label = "Sud (J1)" if s.current == "sud" else "Nord (J2)"
st.markdown(f"""
<div class="stat-row">
  <div class="stat-card"><div class="stat-label">Tour actuel</div><div class="stat-value">{player_label}</div></div>
  <div class="stat-card"><div class="stat-label">N° de tour</div><div class="stat-value">{s.tour}</div></div>
  <div class="stat-card"><div class="stat-label">Score Sud J1</div><div class="stat-value">{s.store_sud}</div></div>
  <div class="stat-card"><div class="stat-label">Score Nord J2</div><div class="stat-value">{s.store_nord}</div></div>
  <div class="stat-card"><div class="stat-label">⏱ Chrono</div><div class="stat-value">{format_time(elapsed)}</div></div>
</div>
""", unsafe_allow_html=True)

# WIN
if s.game_over:
    st.markdown(f"""
    <div class="win-banner">
      <div class="win-trophy">{s.winner_emoji}</div>
      <div class="win-title">{s.winner_title}</div>
      <div class="win-sub">{s.winner_msg}</div>
      <div class="win-scores">
        <div class="win-score-item"><div class="ws-lbl">Sud (J1)</div><div class="ws-val">{s.store_sud}</div></div>
        <div class="win-score-item" style="align-self:center;color:#a8d5b0;font-size:24px;">vs</div>
        <div class="win-score-item"><div class="ws-lbl">Nord (J2)</div><div class="ws-val">{s.store_nord}</div></div>
      </div>
      <div class="win-time">⏱ Durée : {format_time(s.elapsed)}</div>
    </div>
    """, unsafe_allow_html=True)
    _, c2, _ = st.columns([2,2,2])
    with c2:
        if st.button("🔄 Nouvelle partie", key="restart"):
            reset_game(); st.rerun()
    st.stop()

# TURN
turn_txt = ("🟡 Tour de <strong>Sud — Joueur 1</strong> · Choisissez une case S1–S7"
            if s.current == "sud" else
            "🔵 Tour de <strong>Nord — Joueur 2</strong> · Choisissez une case N1–N7")
st.markdown(f'<div class="turn-box">{turn_txt}</div>', unsafe_allow_html=True)

# ── PLATEAU ───────────────────────────────────────────────────────────────────
col_l, col_board, col_r = st.columns([1, 7, 1])

# RESERVE NORD
with col_l:
    store_dots = "".join(['<div class="seed-ball"></div>'] * min(s.store_nord, 20))
    extra_n = f'<div style="color:#f0e68c;font-size:9px;font-weight:700;">+{s.store_nord-20}</div>' if s.store_nord > 20 else ""
    cls = "store-outer active-store" if s.current == "nord" else "store-outer"
    st.markdown(f"""
    <div class="{cls}">
      <div class="store-lbl">Nord J2</div>
      <div class="store-num">{s.store_nord}</div>
      <div class="store-dots">{store_dots}{extra_n}</div>
      <div class="store-seed">graines</div>
    </div>
    """, unsafe_allow_html=True)

with col_board:
    st.markdown('<div class="board-outer"><div class="board-inner">', unsafe_allow_html=True)

    # ── RANGÉE NORD ──
    st.markdown('<div class="board-lbl">⬅ Nord (Joueur 2) —  N7 · N6 · N5 · N4 · N3 · N2 · N1</div>', unsafe_allow_html=True)

    ncols = st.columns(7)
    for ci, pi in enumerate(NORD_IDX):
        with ncols[ci]:
            count   = s.pits[pi]
            lbl     = pit_label(pi)
            enabled = (s.current == "nord" and count > 0 and not s.game_over)
            pit_cls = "pit-wrap active-pit" if enabled else "pit-wrap inactive-pit"
            st.markdown(f"""
            <div class="{pit_cls}">
              <div class="pit-lbl">{lbl}</div>
              {seeds_html(count, 8)}
              <div class="pit-count">{count}</div>
            </div>
            """, unsafe_allow_html=True)
            if enabled:
                if st.button("▶", key=f"n_{pi}", help=f"Jouer {lbl}"):
                    make_move(pi); st.rerun()
            else:
                st.markdown('<div style="height:28px;"></div>', unsafe_allow_html=True)

    st.markdown('<div class="sep-line">━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</div>', unsafe_allow_html=True)

    # ── RANGÉE SUD ──
    scols = st.columns(7)
    for ci, pi in enumerate(SUD_IDX):
        with scols[ci]:
            count   = s.pits[pi]
            lbl     = pit_label(pi)
            enabled = (s.current == "sud" and count > 0 and not s.game_over)
            pit_cls = "pit-wrap active-pit" if enabled else "pit-wrap inactive-pit"
            if enabled:
                if st.button("▶", key=f"s_{pi}", help=f"Jouer {lbl}"):
                    make_move(pi); st.rerun()
            else:
                st.markdown('<div style="height:28px;"></div>', unsafe_allow_html=True)
            st.markdown(f"""
            <div class="{pit_cls}">
              <div class="pit-lbl">{lbl}</div>
              {seeds_html(count, 8)}
              <div class="pit-count">{count}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown('<div class="board-lbl" style="margin-top:8px;">S1 · S2 · S3 · S4 · S5 · S6 — Sud (Joueur 1) ➡</div>', unsafe_allow_html=True)
    st.markdown('</div></div>', unsafe_allow_html=True)  # inner + outer

# RESERVE SUD
with col_r:
    store_dots2 = "".join(['<div class="seed-ball"></div>'] * min(s.store_sud, 20))
    extra_s = f'<div style="color:#f0e68c;font-size:9px;font-weight:700;">+{s.store_sud-20}</div>' if s.store_sud > 20 else ""
    cls2 = "store-outer active-store" if s.current == "sud" else "store-outer"
    st.markdown(f"""
    <div class="{cls2}">
      <div class="store-lbl">Sud J1</div>
      <div class="store-num">{s.store_sud}</div>
      <div class="store-dots">{store_dots2}{extra_s}</div>
      <div class="store-seed">graines</div>
    </div>
    """, unsafe_allow_html=True)

# ── LOG + BOUTON ──────────────────────────────────────────────────────────────
st.markdown("<br>", unsafe_allow_html=True)
lc, hc, bc = st.columns([3, 3, 2])

with lc:
    st.markdown(f"""
    <div class="log-box">
      <div class="log-title">Dernier coup</div>
      <div class="log-text">{s.last_move}</div>
    </div>
    """, unsafe_allow_html=True)

with hc:
    hist_html = "<br>".join(
        [f'<div class="hist-item">{i+1}. {h}</div>' for i, h in enumerate(s.history)]
    ) or '<div class="hist-item">—</div>'
    st.markdown(f"""
    <div class="log-box">
      <div class="log-title">Historique</div>
      {hist_html}
    </div>
    """, unsafe_allow_html=True)

with bc:
    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("🔄 Nouvelle partie", key="reset_btn"):
        reset_game(); st.rerun()

# chrono auto-refresh
if not s.game_over:
    time.sleep(1)
    st.rerun()
