import json
import time
from html import escape

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="AI Hallucination Challenge", page_icon="🧠", layout="wide")

st.markdown(
    """
<style>
.stApp {
    background:
      radial-gradient(circle at 15% 20%, rgba(167, 57, 255, 0.35), transparent 28%),
      radial-gradient(circle at 85% 30%, rgba(0, 182, 255, 0.28), transparent 30%),
      radial-gradient(circle at 40% 85%, rgba(94, 0, 255, 0.20), transparent 30%),
      linear-gradient(140deg, #0a0f3d 0%, #14106a 45%, #090d33 100%);
    color: #eff3ff;
}
.block-container { max-width: 1120px; padding-top: 1.3rem; padding-bottom: 0.6rem; }
.hero-wrap {
    border-radius: 24px; padding: 1rem 1.3rem; margin-bottom: 0.65rem;
    background: linear-gradient(135deg, rgba(35, 63, 153, 0.45), rgba(123, 33, 164, 0.35));
    border: 1px solid rgba(133, 219, 255, 0.25); box-shadow: 0 20px 55px rgba(8, 11, 45, 0.55);
}
.hero-title { margin: 0 0 0.15rem 0; font-size: clamp(1.4rem, 2.1vw, 1.95rem); color: #f4f6ff; }
.hero-sub { margin: 0; color: #ced8ff; font-size: 0.94rem; }
.glass-card {
    border-radius: 18px; padding: 0.75rem 0.9rem; margin-top: 0.5rem;
    background: linear-gradient(145deg, rgba(31, 53, 132, 0.45), rgba(125, 40, 173, 0.26));
    border: 1px solid rgba(109, 213, 255, 0.26); box-shadow: 0 10px 24px rgba(8, 12, 46, 0.45);
}
.stat-pill {
    display: inline-block; margin-right: 0.45rem; margin-bottom: 0.2rem;
    padding: 0.32rem 0.65rem; border-radius: 999px; color: #eff3ff; font-size: 0.86rem;
    border: 1px solid rgba(147, 225, 255, 0.35);
    background: linear-gradient(95deg, rgba(173, 58, 255, 0.34), rgba(33, 124, 255, 0.34));
}
div[data-testid="stVerticalBlock"]:has(#chat-shell-root) {
    border-radius: 24px; margin-top: 0.7rem; padding: 0.9rem; min-height: 620px;
    background: linear-gradient(145deg, rgba(12, 22, 84, 0.55), rgba(86, 35, 138, 0.34));
    border: 1px solid rgba(133, 219, 255, 0.22); box-shadow: 0 14px 34px rgba(8, 12, 46, 0.55);
}
div[data-testid="stVerticalBlock"]:has(#chat-history-root) {
    border-radius: 14px; margin-bottom: 0.45rem; background: rgba(8, 15, 60, 0.18);
    border: 1px solid rgba(132, 214, 255, 0.18);
}
div[data-testid="stVerticalBlock"]:has(#chat-history-root) [data-testid="stVerticalBlockBorderWrapper"] { border: none; background: transparent; }
div[data-testid="stVerticalBlock"]:has(#chat-footer-root) {
    border-top: 1px solid rgba(132, 214, 255, 0.22); padding-top: 0.62rem;
    background: linear-gradient(180deg, rgba(40, 28, 96, 0.05), rgba(40, 28, 96, 0.22));
}
.msg-row { display: flex; align-items: flex-end; gap: 0.45rem; margin: 0.35rem 0; }
.msg-row.user { justify-content: flex-end; padding-right: 0.2rem; }
.msg-row.assistant { justify-content: flex-start; padding-left: 0.2rem; }
.bubble { max-width: 78%; border-radius: 14px; padding: 0.58rem 0.76rem; line-height: 1.28rem; border: 1px solid rgba(140, 220, 255, 0.25); }
.user-bubble { background: linear-gradient(90deg, rgba(162, 44, 255, 0.9), rgba(56, 108, 255, 0.88)); color: #f7f9ff; }
.assistant-bubble { background: rgba(17, 30, 98, 0.72); color: #eef3ff; }
.avatar {
    width: 28px; height: 28px; border-radius: 50%; display: inline-flex; align-items: center; justify-content: center;
    flex: 0 0 28px; font-size: 0.92rem; border: 1px solid rgba(142, 221, 255, 0.35);
    box-shadow: 0 6px 14px rgba(13, 18, 58, 0.45);
}
.avatar-user { background: linear-gradient(135deg, rgba(173, 58, 255, 0.95), rgba(49, 110, 255, 0.9)); }
.avatar-assistant { background: linear-gradient(135deg, rgba(23, 52, 145, 0.95), rgba(24, 133, 255, 0.9)); }
.option-chip {
    margin: 0.35rem 0 0.35rem 2.05rem; padding: 0.56rem 0.72rem; border-radius: 11px;
    border: 1px solid rgba(132, 214, 255, 0.26); background: rgba(12, 21, 80, 0.42);
    color: #ecf1ff; line-height: 1.2rem; font-size: 0.93rem; max-width: 78%;
}
.chat-note { margin: 0.3rem 0 0.6rem 2.05rem; color: #d4dcff; font-size: 0.9rem; }
.footer-label { margin: 0 0 0.35rem 0.1rem; color: #e3eaff; font-size: 0.86rem; }
.send-row-fix { margin-top: 0.16rem; }
div[data-testid="stVerticalBlock"]:has(#answer-row-root) { padding-left: 0.5rem; padding-right: 0.5rem; }
.stSelectbox label { color: #e6ecff !important; font-weight: 600; }
div[data-baseweb="select"] > div { background: rgba(10, 20, 78, 0.75) !important; border: 1px solid rgba(126, 215, 255, 0.28) !important; border-radius: 12px !important; }
.stButton > button {
    width: 100%; border: none; color: #f5f8ff; border-radius: 12px; height: 2.55rem; font-weight: 700;
    background: linear-gradient(90deg, #9927ff 0%, #2d62ff 100%); box-shadow: 0 10px 24px rgba(84, 56, 230, 0.45);
}
.stButton > button:hover { filter: brightness(1.07); transform: translateY(-1px); }
.stAlert { border-radius: 10px; border: 1px solid rgba(124, 219, 255, 0.2); }
.st-key-pending_tick { display: none; }
</style>
""",
    unsafe_allow_html=True,
)

st.markdown(
    """
<div class="hero-wrap">
  <h1 class="hero-title">🧠 AI Hallucination Challenge</h1>
  <p class="hero-sub">Ask by selecting a concept, review AI responses, and spot the hallucination.</p>
</div>
""",
    unsafe_allow_html=True,
)

try:
    with open("questions.json", "r", encoding="utf-8") as f:
        questions = json.load(f)
except FileNotFoundError:
    st.error("❌ questions.json file not found!")
    st.stop()
except json.JSONDecodeError:
    st.error("❌ Invalid JSON format in questions.json!")
    st.stop()

defaults = {
    "score": 0,
    "asked_questions": [],
    "chat_history": [
        {
            "role": "assistant",
            "text": "Pick a concept from the dropdown below to begin. I will return 4 explanations and you choose the incorrect one.",
        }
    ],
    "active_question": None,
    "auto_scroll_chat": False,
    "reset_question_selector": False,
    "pending_question": None,
    "pending_started_at": None,
}
for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

all_questions = list(questions.keys())
remaining_questions = [q for q in all_questions if q not in st.session_state.asked_questions]
total_questions = len(all_questions)
completed_questions = len(st.session_state.asked_questions)

if (
    st.session_state.pending_question is not None
    and st.session_state.pending_started_at is not None
    and time.time() - st.session_state.pending_started_at >= 3
):
    q_key = st.session_state.pending_question
    data = questions[q_key]
    response_msg = {
        "role": "assistant",
        "text": "Here are 4 AI-generated explanations. Choose the incorrect one.",
        "options": {
            "1": data["response1"],
            "2": data["response2"],
            "3": data["response3"],
            "4": data["response4"],
        },
        "question_key": q_key,
    }
    if st.session_state.chat_history and st.session_state.chat_history[-1].get("thinking"):
        st.session_state.chat_history[-1] = response_msg
    else:
        st.session_state.chat_history.append(response_msg)
    st.session_state.active_question = q_key
    st.session_state.pending_question = None
    st.session_state.pending_started_at = None
    st.session_state.auto_scroll_chat = True
    st.rerun()

if st.session_state.reset_question_selector:
    st.session_state.next_question_select = "-- Select a question --"
    st.session_state.reset_question_selector = False

st.markdown(
    f"""
<div class="glass-card">
  <span class="stat-pill">🏆 Score: {st.session_state.score}</span>
  <span class="stat-pill">✅ Completed: {completed_questions}/{total_questions}</span>
</div>
""",
    unsafe_allow_html=True,
)

thinking_present = False
with st.container():
    st.markdown('<div id="chat-shell-root"></div>', unsafe_allow_html=True)

    with st.container(height=460, border=False):
        st.markdown('<div id="chat-history-root"></div>', unsafe_allow_html=True)
        for idx, msg in enumerate(st.session_state.chat_history):
            role = msg["role"]
            bubble_class = "user-bubble" if role == "user" else "assistant-bubble"
            avatar_class = "avatar-user" if role == "user" else "avatar-assistant"
            avatar_icon = "🧑" if role == "user" else "🤖"
            safe_text = escape(msg["text"])

            if msg.get("thinking"):
                thinking_present = True
                st.markdown(
                    f"""
<div class="msg-row assistant">
  <span class="avatar {avatar_class}">{avatar_icon}</span>
  <div class="bubble {bubble_class}">
    <span class="thinking-text" data-phrases="Consulting a panel of LLMs...|Cross-checking candidate answers...|Ranking explanations for clarity...">
      Consulting a panel of LLMs...
    </span>
  </div>
</div>
""",
                    unsafe_allow_html=True,
                )
            elif role == "user":
                st.markdown(
                    f'<div class="msg-row user"><div class="bubble {bubble_class}">{safe_text}</div><span class="avatar {avatar_class}">{avatar_icon}</span></div>',
                    unsafe_allow_html=True,
                )
            else:
                st.markdown(
                    f'<div class="msg-row assistant"><span class="avatar {avatar_class}">{avatar_icon}</span><div class="bubble {bubble_class}">{safe_text}</div></div>',
                    unsafe_allow_html=True,
                )

            if msg.get("options"):
                for option_id, option_text in msg["options"].items():
                    st.markdown(
                        f'<div class="option-chip"><b>{option_id}.</b> {escape(option_text)}</div>',
                        unsafe_allow_html=True,
                    )

                if st.session_state.active_question == msg.get("question_key"):
                    st.markdown('<div class="chat-note">Choose one answer from this message:</div>', unsafe_allow_html=True)
                    with st.container():
                        st.markdown('<div id="answer-row-root"></div>', unsafe_allow_html=True)
                        choice_cols = st.columns(5)
                    labels = ["1", "2", "3", "4", "No hallucination"]
                    for col_idx, label in enumerate(labels):
                        with choice_cols[col_idx]:
                            if st.button(label, key=f"choose_{idx}_{label}", use_container_width=True):
                                correct = questions[st.session_state.active_question]["answer"]
                                normalized = "None" if label == "No hallucination" else label
                                is_correct = normalized == correct
                                feedback = "✅ Correct! Great catch." if is_correct else (
                                    "❌ Not quite. There was no hallucination in these responses."
                                    if correct == "None"
                                    else f"❌ Not quite. The hallucination was in option {correct}."
                                )
                                st.session_state.score += int(is_correct)
                                st.session_state.chat_history.append({"role": "user", "text": f"My answer: {label}"})
                                st.session_state.chat_history.append({"role": "assistant", "text": feedback})
                                st.session_state.asked_questions.append(st.session_state.active_question)
                                st.session_state.active_question = None
                                st.session_state.auto_scroll_chat = True
                                st.rerun()

    with st.container():
        st.markdown('<div id="chat-footer-root"></div>', unsafe_allow_html=True)
        if remaining_questions:
            st.markdown('<div class="footer-label">Select a question to ask the agent</div>', unsafe_allow_html=True)
            entry_cols = st.columns([6, 1.3], vertical_alignment="bottom")
            with entry_cols[0]:
                selected_question = st.selectbox(
                    "Select a question to ask the agent",
                    ["-- Select a question --"] + remaining_questions,
                    key="next_question_select",
                    label_visibility="collapsed",
                )
            with entry_cols[1]:
                st.markdown('<div class="send-row-fix"></div>', unsafe_allow_html=True)
                send_clicked = st.button("Send", use_container_width=True)

            if send_clicked:
                if selected_question == "-- Select a question --":
                    st.warning("Please choose one question from the list.")
                elif st.session_state.active_question is not None:
                    st.warning("Please answer the current question before asking a new one.")
                elif st.session_state.pending_question is not None:
                    st.warning("Please wait while the agent prepares the current response.")
                else:
                    st.session_state.chat_history.append({"role": "user", "text": selected_question})
                    st.session_state.chat_history.append({"role": "assistant", "text": "Consulting a panel of LLMs...", "thinking": True})
                    st.session_state.pending_question = selected_question
                    st.session_state.pending_started_at = time.time()
                    st.session_state.reset_question_selector = True
                    st.session_state.auto_scroll_chat = True
                    st.rerun()
        else:
            st.success(f"🎉 Challenge complete! Final score: {st.session_state.score}/{total_questions}")
            if st.button("Start Over", use_container_width=True):
                st.session_state.score = 0
                st.session_state.asked_questions = []
                st.session_state.active_question = None
                st.session_state.pending_question = None
                st.session_state.pending_started_at = None
                st.session_state.chat_history = [{"role": "assistant", "text": "Session restarted. Pick a concept to begin again."}]
                st.session_state.reset_question_selector = True
                st.session_state.auto_scroll_chat = True
                st.rerun()

if st.session_state.auto_scroll_chat:
    components.html(
        """
<script>
const historyAnchor = window.parent.document.querySelector("#chat-history-root");
if (historyAnchor) {
  const historyBlock = historyAnchor.closest('div[data-testid="stVerticalBlock"]');
  if (historyBlock) historyBlock.scrollTop = historyBlock.scrollHeight;
}
</script>
""",
        height=0,
    )
    st.session_state.auto_scroll_chat = False

if st.session_state.pending_question is not None:
    st.button("pending-tick", key="pending_tick")
    components.html(
        """
<script>
setTimeout(() => {
  const tickBtn = window.parent.document.querySelector('.st-key-pending_tick button');
  if (tickBtn) tickBtn.click();
}, 3200);
</script>
""",
        height=0,
    )

if thinking_present:
    components.html(
        """
<script>
const spans = window.parent.document.querySelectorAll('.thinking-text');
spans.forEach((span) => {
  const phrases = (span.getAttribute('data-phrases') || '').split('|').filter(Boolean);
  if (!phrases.length) return;
  let idx = 0;
  span.textContent = phrases[0];
  const interval = setInterval(() => {
    idx = (idx + 1) % phrases.length;
    span.textContent = phrases[idx];
  }, 900);
  setTimeout(() => clearInterval(interval), 3200);
});
</script>
""",
        height=0,
    )
