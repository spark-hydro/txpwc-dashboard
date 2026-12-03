from urllib.parse import quote

import streamlit as st

from components.sidebar import render_sidebar
from config.settings import APP_ICON, APP_TITLE
from core.utils.content import load_data_driven, get_data_driven_path
from core.utils.page_content import build_outline_and_html, render_floating_outline
from core.utils.visual_kit import Card, HeroStat, render_cards, render_cta, render_hero_stats

# The tool that answers questions from the finished runs, opened on its Pecos tab.
# One place to change the link.
ASK_RUNS_URL = "https://dauresy.github.io/check/#pecos"
# The tool reads "#pecos&q=<question>": each button opens it on the Pecos tab with its question
# already asked (the text after "#" never travels to a server). If it ever stops doing that,
# set this to False so the buttons fall back to the plain "#pecos" link.
TOOL_TAKES_QUESTION = True


def tool_url(question: str | None = None) -> str:
    if TOOL_TAKES_QUESTION and question:
        return f"{ASK_RUNS_URL}&q={quote(question)}"
    return ASK_RUNS_URL

# Page config
st.set_page_config(
    page_title=f"{APP_TITLE} | Data-Driven",
    page_icon=APP_ICON,
    layout="wide",
)

# Sidebar selections
context = render_sidebar()

# Load markdown text and actual file path
md_file_path = get_data_driven_path(context.basin_id, context.model_type)
md_text = load_data_driven(context.basin_id, context.model_type)

# The Pecos content has <!-- SPLIT:... --> markers so cards can be injected between
# markdown fragments. Other basins fall back to a single, unsplit render.
SPLIT_MARKERS = [
    "<!-- SPLIT:hero -->",
    "<!-- SPLIT:question-cards -->",
    "<!-- SPLIT:privacy-cards -->",
    "<!-- SPLIT:roadmap-cards -->",
    "<!-- SPLIT:limits -->",
]
has_splits = all(marker in md_text for marker in SPLIT_MARKERS)

if has_splits:
    frags = []
    rest = md_text
    for marker in SPLIT_MARKERS:
        head, rest = rest.split(marker)
        frags.append(head)
    frags.append(rest)
    built = [build_outline_and_html(f, md_file_path) for f in frags]
    toc = [item for t, _ in built for item in t]
    htmls = [h for _, h in built]
else:
    toc, rendered_md = build_outline_and_html(md_text, md_file_path)

# Show floating outline
st.html(render_floating_outline(toc))

if not has_splits:
    st.markdown(rendered_md, unsafe_allow_html=True)
else:
    # 1. Overview, then the headline numbers and the way in.
    st.markdown(htmls[0], unsafe_allow_html=True)

    render_hero_stats([
        HeroStat("14", "release scenarios, each already run for two periods", anchor="q-trust", cue="Why believe it"),
        HeroStat("0.84–25 MGD", "volume range one fraction covers"),
        HeroStat("400 km", "of river followed from the release", anchor="q-reach", cue="See what it shows"),
        HeroStat("Flow only", "no salinity or water quality yet"),
    ])
    render_cta(
        "💬", "Ask the runs",
        "Type or speak, in English or Spanish, where to release and how much. "
        "It opens in the “Example: Pecos” tab. Nothing you write leaves your computer.",
        ASK_RUNS_URL, "Open the tool ↗",
    )

    # 2. The questions a stakeholder arrives with, each with a way in.
    st.markdown(htmls[1], unsafe_allow_html=True)
    render_cards([
        Card(
            "🌊", "How much of my release reaches the river downstream?",
            '<div class="vk-card-quote">“Release 10 MGD at site B”</div>'
            "Shows the share of the discharge that is still in the river at each gauge along "
            "400 km. For 10 MGD at site B, 72 % of it is still in the river at Girvin. "
            "Also works in Spanish: “Libera 10 MGD en el sitio B”.",
            card_id="q-reach", status="live",
            action=("Try it ↗", tool_url("Release 10 MGD at site B")),
        ),
        Card(
            "⚖️", "Which site raises low flow the most?",
            '<div class="vk-card-quote">“Compare sites A, B and C at 25 MGD”</div>'
            "Puts the three sites (A, Orla / Salt Creek; B, Pecos / Barstow; C, Girvin) side by "
            "side: how much reaches Girvin and the mouth, and how the low flow changes.",
            card_id="q-sites", status="live",
            action=("Try it ↗", tool_url("Compare sites A, B and C at 25 MGD")),
        ),
        Card(
            "🌵", "What happens in a dry year, or in summer?",
            '<div class="vk-card-quote">“Release 10 MGD at site A in the dry year 2003”</div>'
            "Choose the whole year, a dry year (2003, or 2024 in the recent set) or June to September. In 2003, 55 % "
            "of a 10 MGD release at site A is still in the river at Girvin.",
            card_id="q-season", status="live",
            action=("Try it ↗", tool_url("Release 10 MGD at site A in the dry year 2003")),
        ),
        Card(
            "📋", "What would the permit applications add?",
            '<div class="vk-card-quote">“What do the permit applications add?”</div>'
            "Takes the volumes of the real applications (0.84 and 4.2 MGD, and 5.04 MGD together) "
            "released at site A. With 4.2 MGD added, the observed median flow at Girvin would go "
            "from 0.16 to 0.26 m³/s. These are the volumes of the applications, not a review of them.",
            card_id="q-permits", status="live",
            action=("Try it ↗", tool_url("What do the permit applications add?")),
        ),
        Card(
            "🏜️", "How many nearly dry days would be left?",
            '<div class="vk-card-quote">“How many dry days would 4.2 MGD at site A leave at Girvin?”</div>'
            "Takes the observed USGS flow of each day and adds the change the model computes. "
            "At Girvin in 2022–2025, the days under 0.1 m³/s would go from 29 % to 0 % of the days.",
            card_id="q-dry", status="live",
            action=("Try it ↗", tool_url("How many dry days would 4.2 MGD at site A leave at Girvin?")),
        ),
        Card(
            "📅", "Which months matter most?",
            '<div class="vk-card-quote">“Which months matter most at Girvin for 10 MGD at site A?”</div>'
            "Month by month at the Girvin gauge. The river is lowest in August (0.06 m³/s), and "
            "that is when 10 MGD from site A would be the biggest part of it (80 %).",
            card_id="q-months", status="live",
            action=("Try it ↗", tool_url("Which months matter most at Girvin for 10 MGD at site A?")),
        ),
        Card(
            "⏳", "Does it matter which years?",
            '<div class="vk-card-quote">“Compare 2003-2009 and 2022-2025 for 10 MGD at site A”</div>'
            "The same release in the two sets of years, side by side. What reaches Girvin is the "
            "same (56 %), but the recent river is far lower (median 0.16 m³/s against 0.70), so "
            "the same water is a much bigger part of it.",
            card_id="q-years", status="live",
            action=("Try it ↗", tool_url("Compare 2003-2009 and 2022-2025 for 10 MGD at site A")),
        ),
        Card(
            "🔎", "Why should I believe the answer?",
            '<div class="vk-card-quote">Open “Why this reply?” under any answer</div>'
            "Every reply shows the scores and probabilities behind it. If no finished run "
            "covers the question, it says so instead of inventing a number.",
            card_id="q-trust", status="live",
            action=("See it work ↗", tool_url("Release 10 MGD at site B")),
        ),
    ])

    # 3. Key finding, how it answers, how it differs from a chat assistant.
    st.markdown(htmls[2], unsafe_allow_html=True)

    # 4. Privacy.
    render_cards([
        Card(
            "🔒", "Nothing is uploaded",
            "Your typed questions stay in the page, and the results of the finished runs are inside "
            "it. No question and no model file is sent to any server.",
        ),
        Card(
            "🎙️", "Voice stays local",
            "If you speak, a small speech model (Whisper) turns the audio into text inside "
            "your browser. The audio is never sent anywhere.",
        ),
        Card(
            "📥", "One-time downloads",
            "The first visit loads some libraries, and the speech model if you use voice, from "
            "a public content network. Nothing you wrote or said is sent with those requests.",
        ),
    ])
    st.markdown(htmls[3], unsafe_allow_html=True)

    # 5. Next and planned, in one grid so the status pills carry the order.
    render_cards([
        Card(
            "🧮", "Volumes between runs",
            "Answer an in-between volume with the fixed fraction and label it “calculated, not run”. "
            "Decline anything outside 0.84–25 MGD or at a site that was not simulated.",
            status="next",
        ),
        Card(
            "🎯", "Choose the next run",
            "Pick which run to do next using value-of-information and coverage equations, so each "
            "new simulation adds the most.",
            status="next",
        ),
        Card(
            "🗺️", "Prediction in space and time",
            "Capture how flow evolves across the basin and through time, not only at one gauge.",
            status="planned",
        ),
        Card(
            "🔍", "Variable importance",
            "Rank which drivers move the outcome, and by how much.",
            status="planned",
        ),
        Card(
            "🚦", "Risk classification",
            "Flag which scenarios are likely to pass a regulatory or ecological threshold. It needs "
            "the salinity module first.",
            status="planned",
        ),
    ])

    # 6. Inputs and outputs, then the limits.
    st.markdown(htmls[4], unsafe_allow_html=True)
    st.markdown(htmls[5], unsafe_allow_html=True)
    st.warning(
        "- **Flow only.** There is no salinity or water quality yet.\n"
        "- **Uncalibrated model.** Its flows in 2003–2009 are 2.5 to 6 times the measured ones, so read "
        "the changes in m³/s, not the percentages.\n"
        "- **Scenarios, not proposals.** Sites A, B and C are points on the river in the model, not "
        "proposed release locations. Only the volumes 0.84, 4.2 and 5.04 MGD come from real permit "
        "applications; 10 and 25 MGD are illustrative, and B and C are hypothetical sites.\n"
        "- **Development build of SWAT+.** The model uses a patch so that GWFLOW water reaches river "
        "flow. The runs will be repeated with another binary.\n"
        "- **Decision accuracy not measured yet.** In the recorded test case the costs and the "
        "accuracy of each action are assumptions.",
        icon="⚠️",
    )
