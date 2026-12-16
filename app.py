import os
import pandas as pd
import streamlit as st

# --- PAGE CONFIGURATION & BRANDING ---
st.set_page_config(
    page_title="Solstone AI | Investor Preview",
    page_icon="assets/solstone-logo.jpg" if os.path.exists("assets/solstone-logo.jpg") else "⚖️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# --- CUSTOM CSS: FOREST GREEN, CREAM & BRONZE THEME WITH SHARP RECTANGULAR EDGES ---
st.markdown(
    """
<style>
    .stApp {
        background-color: #f6f3ea;
        color: #16261d;
    }
    .block-container {
        padding-top: 1.5rem;
        padding-bottom: 2rem;
    }
    div[data-testid="stSidebarNav"] {
        display: none;
    }
    section[data-testid="stSidebar"] {
        background-color: #1c3527;
        color: #f6f3ea;
    }
    section[data-testid="stSidebar"] .stMarkdown,
    section[data-testid="stSidebar"] label,
    section[data-testid="stSidebar"] p,
    section[data-testid="stSidebar"] span {
        color: #f6f3ea;
    }

    /* Enforce Rectangular Square Edges (No Rounded Corners) */
    .stDataFrame,
    div[data-testid="stVerticalBlockBorderWrapper"],
    .license-card,
    .stAlert,
    div[data-testid="stExpander"],
    .step-banner,
    .concept-box,
    .guidance-box {
        border-radius: 0px !important;
    }

    /* Sidebar Navigation & Action Buttons */
    section[data-testid="stSidebar"] .stButton > button {
        border-radius: 0px !important;
        text-align: left;
        border: 1px solid rgba(230, 145, 56, 0.35);
        box-shadow: none;
        background-color: rgba(255, 255, 255, 0.04);
        color: #f6f3ea !important;
        font-weight: 500;
        transition: all 0.2s ease-in-out;
    }
    section[data-testid="stSidebar"] .stButton > button:hover {
        background-color: rgba(230, 145, 56, 0.18);
        color: #ffffff !important;
        border-color: #e69138;
    }

    /* Main Canvas Buttons */
    .stButton > button {
        border-radius: 0px !important;
        border: 1px solid #2b4c3b;
        background-color: #ffffff;
        color: #16261d;
        font-weight: 500;
    }
    .stButton > button:hover {
        border-color: #e69138;
        background-color: #fdfaf2;
    }

    /* Primary buttons */
    button[kind="primary"] {
        background-color: #e69138 !important;
        color: #142219 !important;
        border-radius: 0px !important;
        font-weight: 700 !important;
        text-align: center !important;
        border: 1px solid #c97924 !important;
    }
    button[kind="primary"]:hover {
        background-color: #d68229 !important;
    }

    /* Rectangular Cards */
    .license-card {
        border: 1px solid #2b4c3b;
        background-color: #ffffff;
        padding: 16px 20px;
        margin-bottom: 14px;
    }
    .license-title {
        font-size: 1.05rem;
        font-weight: 700;
        color: #16261d;
        margin-bottom: 4px;
    }
    .license-meta {
        font-size: 0.85rem;
        color: #4b5d52;
        margin-bottom: 10px;
    }
    .license-endorsements {
        font-size: 0.9rem;
        line-height: 1.5;
        color: #16261d;
        white-space: normal;
        word-wrap: break-word;
    }
    .concept-box {
        border: 1px solid #2b4c3b;
        background-color: #eef3ee;
        padding: 10px 14px;
        margin: 8px 0 12px 0;
        font-size: 0.92rem;
    }
    .guidance-box {
        border: 1px solid #e69138;
        background-color: #fff9f0;
        padding: 12px 16px;
        margin: 10px 0 14px 0;
        font-size: 0.92rem;
    }

    h1, h2, h3 {
        color: #16261d;
        font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
    }
</style>
""",
    unsafe_allow_html=True,
)


def resolve_logo_path():
    candidates = [
        "assets/solstone-logo.jpg",
        "assets/solstone-logo.png",
        "assets/logo.jpg",
        "assets/logo.png",
        "solstone-logo.jpg",
        "solstone-logo.png",
    ]
    for path in candidates:
        if os.path.exists(path):
            return path
    return None


# --- MOCK DATA: HOME-STATE FIRST PROFILES ---
ENTITIES_DATA = {
    "Superhero Brewery": {
        "company": "Superhero Brewery",
        "hq": "Virginia",
        "type": "Home-State Brewery (VA)",
        "default_context": [
            "JURIS - VIRGINIA (VA)",
            "COMMODITY - BEER / MALT BEVERAGE",
            "LICENSE - BREWERY (HOME STATE)",
        ],
        "deadlines": [
            {
                "severity": "HIGH",
                "text": "COLORADO BRAND & SOLE-SOURCE FILING BEFORE SHIPMENT",
                "action": "Register CO brands/labels and file sole-source proof prior to wholesale shipment",
            },
            {
                "severity": "NORMAL",
                "text": "TTB BREWER'S NOTICE & COLA VERIFICATION",
                "action": "Confirm active TTB Brewer's Notice and approved COLAs for all shipped SKUs",
            },
        ],
    },
    "ABC Winery": {
        "company": "ABC Winery",
        "hq": "Virginia",
        "type": "Home-State Winery (VA)",
        "default_context": [
            "JURIS - VIRGINIA (VA)",
            "COMMODITY - WINE / VINOUS",
            "LICENSE - WINERY (HOME STATE)",
        ],
        "deadlines": [
            {
                "severity": "NORMAL",
                "text": "ANNUAL WINE SHIPPING & EXCISE SCHEDULE REVIEW",
                "action": "Verify direct and wholesale shipping filings",
            }
        ],
    },
    "Zed Distillery": {
        "company": "Zed Distillery",
        "hq": "Virginia",
        "type": "Home-State Distillery (VA)",
        "default_context": [
            "JURIS - VIRGINIA (VA)",
            "COMMODITY - SPIRITS",
            "LICENSE - DISTILLERY (HOME STATE)",
        ],
        "deadlines": [],
    },
    "Wyngman Brewing Co.": {
        "company": "Wyngman Brewing Co.",
        "hq": "Colorado",
        "type": "Home-State Brewery (CO)",
        "default_context": [
            "JURIS - COLORADO (CO)",
            "COMMODITY - BEER / MALT BEVERAGE",
            "LICENSE - BREWERY (HOME STATE)",
        ],
        "deadlines": [
            {
                "severity": "HIGH",
                "text": "COLORADO BREWERY LICENSE RENEWAL & FILING CHECK",
                "action": "Verify annual renewal and brand registrations",
            }
        ],
    },
}

DEFAULT_QUESTION = "Can an out-of-state brewery self-distribute beer directly to licensed retailers in Colorado?"

DEFAULT_CONCEPTS_SEARCHED = [
    "Out-of-state sales & licensing",
    "Self-distribution & wholesale fulfillment",
]

LEGAL_AUTHORITIES = [
    {
        "citation": "C.R.S. § 44-3-407",
        "label": "Wholesaler's license - discrimination in wholesale sales prohibited - rules",
        "text": (
            "A wholesaler's liquor license shall be issued to persons desiring to sell vinous and spirituous liquors or "
            "malt liquors at wholesale to licensed retailers. Wholesalers are authorized to purchase alcohol from authorized "
            "manufacturers and importers and store, warehouse, transport, and distribute products across designated licensed "
            "premises. A wholesaler shall not discriminate in price, discounts, service, or delivery among retailers similarly "
            "situated, nor grant unlawful inducements or extensions of credit contrary to statutory allowances. Licensed "
            "wholesalers must file price schedules and reports as mandated by the state licensing authority."
        ),
    },
    {
        "citation": "C.R.S. § 44-3-406 (1)",
        "label": "Nonresident manufacturers and importers of malt liquor",
        "text": (
            "A nonresident manufacturer's or importer's license shall be issued to persons operating a brewery or importing "
            "malt liquor from outside Colorado who sell or ship malt liquors into Colorado to licensed malt liquor wholesalers. "
            "Such out-of-state entities must hold all necessary federal basic permits and comply with state reporting, fee, "
            "and excise tax obligations."
        ),
    },
    {
        "citation": "1 CCR 203-2, Regulation 47-924 & Regulation 47-100 (B-C)",
        "label": "Importation and Sole Source of Supply/Brand Registration; Manufacturer & Nonresident Manufacturer Definitions",
        "text": (
            "Regulation 47-924: No licensed Colorado wholesaler or importer shall import or sell vinous or spirituous liquors "
            "or malt liquor unless the brand and supplier have been registered with the Division and designated as an "
            "authorized primary source of supply. Suppliers must identify Colorado designated wholesalers authorized to "
            "distribute their brands."
            "<br><br>"
            "Regulation 47-100 (B-C): “Manufacturer” means a Colorado licensed brewery, winery, "
            "limited winery, distillery, vintner’s restaurant, distillery pub or brew pub as defined by section 44-3-103, "
            "C.R.S. “Nonresident manufacturer” means a Colorado licensee that manufactures malt liquor or fermented malt "
            "beverages outside the state of Colorado and has been issued a Brewer's Notice by the Alcohol and Tobacco Tax "
            "and Trade Bureau."
        ),
    },
    {
        "citation": "CO LED DR 8500 (2026) & CDOR Excise 13 & 21",
        "label": "LED Official Fee Schedule - Out-of-State Suppliers; Out-of-State Supplier Exemption from Monthly Reporting",
        "text": (
            "CO LED DR 8500 (2026): Out-of-state suppliers and nonresident manufacturers shipping into Colorado are subject "
            "to an initial state application fee of $1,550 and an annual license fee of $300 (Manufacturer/Importer Malt, "
            "Vinous, Spirituous). Winery Direct Shipper Permit fee is $100. Sole source fee is $100. New product brand "
            "registration fee is $0."
            "<br><br>"
            "CDOR Excise 13 & 21: Nonresident manufacturers and out-of-state suppliers shipping "
            "beer, wine, or spirits to licensed Colorado wholesalers are NOT required to file monthly sales reports or "
            "follow-up activity returns with the state. The legal burden of submitting monthly excise tax returns "
            "(DR 0442 / DR 0445) and reporting quantities received falls exclusively upon the Colorado in-state "
            "wholesaler. Out-of-state suppliers are only required to file initial brand registrations and wholesaler "
            "designations pursuant to Regulation 47-924."
        ),
    },
]

SHIPPING_REQUIREMENTS = [
    (
        "C.R.S. § 44-3-406 (1): A nonresident manufacturer's or importer's license shall be issued to persons "
        "operating a brewery or importing malt liquor from outside Colorado who sell or ship malt liquors into "
        "Colorado to licensed malt liquor wholesalers. Such out-of-state entities must hold all necessary federal "
        "basic permits and comply with state reporting, fee, and excise tax obligations."
    ),
    (
        "1 CCR 203-2, Regulation 47-924: No licensed Colorado wholesaler or importer shall import or sell vinous or "
        "spirituous liquors or malt liquor unless the brand and supplier have been registered with the Division and "
        "designated as an authorized primary source of supply. Suppliers must identify Colorado designated wholesalers "
        "authorized to distribute their brands."
    ),
    (
        "CO LED DR 8500 (2026): Out-of-state suppliers and nonresident manufacturers shipping into Colorado are subject "
        "to an initial state application fee of $1,550 and an annual license fee of $300 (Manufacturer/Importer Malt, "
        "Vinous, Spirituous). Winery Direct Shipper Permit fee is $100. Sole source fee is $100. New product brand "
        "registration fee is $0."
    ),
    (
        "CDOR Excise 13 & 21: Nonresident manufacturers and out-of-state suppliers shipping beer, wine, or spirits "
        "to licensed Colorado wholesalers are NOT required to file monthly sales reports or follow-up activity returns "
        "with the state. The legal burden of submitting monthly excise tax returns (DR 0442 / DR 0445) and reporting "
        "quantities received falls exclusively upon the Colorado in-state wholesaler. Out-of-state suppliers are only "
        "required to file initial brand registrations and wholesaler designations pursuant to Regulation 47-924."
    ),
]

RELATED_FAQS = [
    "What licenses are required for an out-of-state brewery to ship beer into Colorado?",
    "Do out-of-state breweries have to register each beer brand and label in Colorado before shipping?",
    "Who pays Colorado excise taxes and files monthly reports on wholesale beer shipments from out of state?",
    "Can an out-of-state brewery have an in-state representative in Colorado without a separate representative license?",
]

PEER_INSIGHT_DATA = {
    "summary": "Three Notch'd Brewery (~20 miles away in Virginia) uses Front Range Distribution to ship beer into Colorado.",
    "licenses_held": "Wholesaler - Malt Liquor (C.R.S. § 44-3-407)",
    "brands_registered": "14 active beer brands registered in Colorado",
}

TM_MONITORING_ROWS = [
    {
        "Docket": "SOL-TM-101",
        "Mark": "CAPE CRUSHER",
        "Client": "Superhero Brewery",
        "Goods": "Beer",
        "Track": "CBL",
        "Last Monitored": "Dec 1, 2026",
        "Status": "Review (saved)",
    },
    {
        "Docket": "SOL-TM-102",
        "Mark": "SOLAR SHIELD",
        "Client": "Superhero Brewery",
        "Goods": "Beer",
        "Track": "CBL",
        "Last Monitored": "Nov 29, 2026",
        "Status": "Review (saved)",
    },
    {
        "Docket": "SOL-TM-103",
        "Mark": "PIEDMONT RESERVE",
        "Client": "ABC Winery",
        "Goods": "Wine",
        "Track": "LBL",
        "Last Monitored": "Dec 2, 2026",
        "Status": "Review (saved)",
    },
    {
        "Docket": "SOL-TM-104",
        "Mark": "SMALL BATCH RYE",
        "Client": "Zed Distillery",
        "Goods": "Distilled spirits",
        "Track": "LBL",
        "Last Monitored": "Not run yet",
        "Status": "Pending",
    },
]

REGISTRY_ROWS = [
    {
        "Company": "SUPERHERO BREWERY LLC",
        "Jurisdictions": "Federal (TTB); Virginia; Colorado",
        "Status": "Licensed",
        "Matched On": "Company name",
        "Permits": 3,
        "Brands": 18,
        "Franchise Rows": 4,
    },
    {
        "Company": "THREE NOTCH'D BREWERY",
        "Jurisdictions": "Federal (TTB); Virginia; Colorado",
        "Status": "Licensed",
        "Matched On": "Company name",
        "Permits": 4,
        "Brands": 14,
        "Franchise Rows": 6,
    },
    {
        "Company": "WYNGMAN BREWING COMPANY LLC",
        "Jurisdictions": "Federal (TTB); Colorado",
        "Status": "Licensed",
        "Matched On": "Company name",
        "Permits": 2,
        "Brands": 9,
        "Franchise Rows": 2,
    },
    {
        "Company": "ABC WINERY HOLDINGS LLC",
        "Jurisdictions": "Federal (TTB); Virginia; Colorado",
        "Status": "Named in records",
        "Matched On": "Company name",
        "Permits": 2,
        "Brands": 11,
        "Franchise Rows": 3,
    },
]


def identify_concepts(question_text: str) -> list:
    """Return up to 2 plain-English concepts searched for a query."""
    q = (question_text or "").lower()
    concepts = []
    if any(k in q for k in ["out-of-state", "out of state", "nonresident", "ship", "import", "license"]):
        concepts.append("Out-of-state sales & licensing")
    if any(k in q for k in ["self-distribute", "self distribute", "wholesaler", "distributor", "retailer", "fulfill"]):
        concepts.append("Self-distribution & wholesale fulfillment")
    if not concepts:
        concepts = DEFAULT_CONCEPTS_SEARCHED.copy()
    return concepts[:2]


# --- SESSION STATE INITIALIZATION ---
if "active_left_tab" not in st.session_state:
    st.session_state.active_left_tab = "RAGnarbot AI"
if "current_company" not in st.session_state:
    st.session_state.current_company = "Superhero Brewery"
if "active_context" not in st.session_state:
    st.session_state.active_context = ENTITIES_DATA["Superhero Brewery"]["default_context"].copy()
if "submitted_query" not in st.session_state:
    st.session_state.submitted_query = DEFAULT_QUESTION
if "query_submitted" not in st.session_state:
    st.session_state.query_submitted = True
if "expand_long_answer" not in st.session_state:
    st.session_state.expand_long_answer = False
if "expand_shipping_reqs" not in st.session_state:
    st.session_state.expand_shipping_reqs = False
if "expanded_laws" not in st.session_state:
    st.session_state.expanded_laws = {}
if "peer_insight_expanded" not in st.session_state:
    st.session_state.peer_insight_expanded = False
if "tm_track_filter" not in st.session_state:
    st.session_state.tm_track_filter = "All"
if "tm_lookback" not in st.session_state:
    st.session_state.tm_lookback = "3 months (100 days)"
if "registry_query" not in st.session_state:
    st.session_state.registry_query = ""


@st.dialog("➕ Add Scope Filter")
def add_context_dialog():
    st.markdown("Add a jurisdiction, commodity, license type, or concept filter to the active inquiry scope.")
    col_c1, col_c2 = st.columns([1, 1.5])
    with col_c1:
        category = st.radio("Category", ["Jurisdiction", "Commodity", "License Type", "Concept"])
    with col_c2:
        if category == "Jurisdiction":
            options = ["Colorado (CO)", "Virginia (VA)", "US (Federal / TTB)", "Maryland (MD)", "District of Columbia (DC)"]
        elif category == "Commodity":
            options = ["Beer / Malt Beverage", "Wine / Vinous", "Spirits"]
        elif category == "License Type":
            options = ["Brewery (Home State)", "Nonresident Manufacturer (Out-of-State)", "Wholesaler", "Importer"]
        else:
            options = ["Out-of-state sales & licensing", "Self-distribution & wholesale fulfillment", "Brand & label registration"]
        selection = st.selectbox("Options", options)

    if st.button("Add Filter", type="primary", use_container_width=True):
        prefix = "JURIS" if category == "Jurisdiction" else category.upper().replace(" TYPE", "")
        tag = f"{prefix} - {selection.upper()}"
        if tag not in st.session_state.active_context:
            st.session_state.active_context.append(tag)
        st.rerun()


# ==============================================================================
# LEFT SIDEBAR: 3 INVESTOR PREVIEW TABS + PROFILE SELECTOR
# ==============================================================================
with st.sidebar:
    logo_path = resolve_logo_path()
    if logo_path:
        st.image(logo_path, use_container_width=True)
    else:
        st.markdown("## ⬡ SOLSTONE.AI")
    st.caption("Investor Preview")
    st.markdown("---")

    st.markdown("**WORKSPACE TABS**")
    for tab_label in ["RAGnarbot AI", "Beverage TM Monitoring", "Database Registry"]:
        is_selected = st.session_state.active_left_tab == tab_label
        btn_type = "primary" if is_selected else "secondary"
        if st.button(tab_label, key=f"left_tab_{tab_label}", type=btn_type, use_container_width=True):
            st.session_state.active_left_tab = tab_label
            st.rerun()

    st.markdown("---")

    company_options = list(ENTITIES_DATA.keys())
    current_idx = company_options.index(st.session_state.current_company)
    selected_co = st.selectbox("Asking Entity / Profile", company_options, index=current_idx)
    if selected_co != st.session_state.current_company:
        st.session_state.current_company = selected_co
        st.session_state.active_context = ENTITIES_DATA[selected_co]["default_context"].copy()
        st.rerun()


# ==============================================================================
# TOP ENTITY HEADER & SCOPE FILTERS
# ==============================================================================
ent = ENTITIES_DATA[st.session_state.current_company]

col_h1, col_h2 = st.columns([3.6, 1.2])
with col_h1:
    st.markdown(f"## {ent['company']}")
    st.caption(f"Origin / HQ: {ent['hq']} | Profile: {ent['type']}")

with col_h2:
    deadline_count = len(ent["deadlines"])
    badge_label = (
        f"⚠️ Action Required ({deadline_count})"
        if deadline_count > 0
        else "✅ No Action Required (0)"
    )
    with st.popover(badge_label, use_container_width=True):
        if deadline_count > 0:
            for d in ent["deadlines"]:
                st.markdown(f"**{d['text']}**")
                st.caption(d["action"])
                st.divider()
        else:
            st.info("No active reminders for this entity.")

st.markdown("**Active Scope Filters:**")
st.caption(
    "Defaults to your home-state profile and base license. "
    "Use + Add to include another state or an additional nonresident/out-of-state license, or click ✕ to remove a filter."
)

filter_cols = st.columns(min(len(st.session_state.active_context) + 1, 5))
with filter_cols[0]:
    if st.button("➕ Add", key="add_scope_btn"):
        add_context_dialog()

for idx, ctx in enumerate(st.session_state.active_context):
    c_idx = (idx + 1) % 5
    if c_idx == 0 and idx > 0:
        filter_cols = st.columns(5)
    with filter_cols[c_idx]:
        if st.button(f"{ctx} ✕", key=f"scope_pill_{idx}"):
            st.session_state.active_context.pop(idx)
            st.rerun()

st.markdown("---")


# ==============================================================================
# TAB 1: RAGNARBOT AI (CHATBOT SEARCH RESULTS UI)
# ==============================================================================
if st.session_state.active_left_tab == "RAGnarbot AI":
    st.subheader("RAGnarbot AI — Step-by-Step Compliance Inquiry")

    with st.form("ragnarbot_form", clear_on_submit=False):
        query_input = st.text_input(
            "Enter your compliance question",
            value=st.session_state.submitted_query,
            placeholder="Ask a question about licensing, self-distribution, shipping, or brand registration...",
        )
        col_b1, col_b2 = st.columns([1.2, 3.0])
        with col_b1:
            submitted = st.form_submit_button("Submit Question", type="primary", use_container_width=True)
        with col_b2:
            if st.form_submit_button("Clear Results", use_container_width=True):
                st.session_state.query_submitted = False
                st.session_state.submitted_query = ""
                st.rerun()

    if submitted:
        st.session_state.submitted_query = query_input.strip() or DEFAULT_QUESTION
        st.session_state.query_submitted = True
        st.rerun()

    if st.session_state.query_submitted and st.session_state.submitted_query:
        concepts_list = identify_concepts(st.session_state.submitted_query)
        concepts_display = "; ".join(concepts_list)
        st.markdown(
            f'<div class="concept-box"><b>Concepts searched:</b> {concepts_display}</div>',
            unsafe_allow_html=True,
        )

        st.markdown("#### Short Answer")
        st.markdown(
            '<div class="guidance-box">'
            "<b>No.</b> Nonresident manufacturer license holders may solicit orders directly from Colorado retailers, "
            "but fulfillment and delivery must go through a licensed in-state Colorado wholesaler rather than "
            "direct self-distribution to retailers."
            "</div>",
            unsafe_allow_html=True,
        )

        btn_long_label = (
            "▾ Hide full answer" if st.session_state.expand_long_answer else "▸ Expand to read full answer"
        )
        if st.button(btn_long_label, key="toggle_full_ans"):
            st.session_state.expand_long_answer = not st.session_state.expand_long_answer
            st.rerun()

        if st.session_state.expand_long_answer:
            st.markdown(
                '<div class="license-card">'
                '<div class="license-title">Full Answer</div>'
                '<div class="license-endorsements">'
                "Under Colorado's three-tier system, out-of-state breweries holding a nonresident manufacturer license "
                "cannot bypass the wholesale tier to self-distribute beer directly to licensed Colorado retailers. "
                "Orders may be solicited from retailers, while physical fulfillment and delivery must be routed through "
                "a licensed Colorado wholesaler."
                "</div>"
                "</div>",
                unsafe_allow_html=True,
            )

        btn_ship_label = (
            "▾ Hide shipping & federal/state requirements"
            if st.session_state.expand_shipping_reqs
            else "▸ Expand shipping & federal/state requirements"
        )
        if st.button(btn_ship_label, key="toggle_ship_reqs"):
            st.session_state.expand_shipping_reqs = not st.session_state.expand_shipping_reqs
            st.rerun()

        if st.session_state.expand_shipping_reqs:
            reqs_html = "<br>".join(f"• {item}" for item in SHIPPING_REQUIREMENTS)
            st.markdown(
                f'<div class="license-card">'
                f'<div class="license-title">Shipping Into Colorado — Federal &amp; State Requirements</div>'
                f'<div class="license-endorsements">{reqs_html}</div>'
                f"</div>",
                unsafe_allow_html=True,
            )

        st.markdown("#### Rules, Regulations & Guidance Used")
        for idx, item in enumerate(LEGAL_AUTHORITIES):
            is_open = st.session_state.expanded_laws.get(idx, False)
            toggle_txt = "▾ Hide text" if is_open else "▸ Expand to read text"
            col_l1, col_l2 = st.columns([3.5, 1.3])
            with col_l1:
                st.markdown(f"**{item['citation']}** — {item['label']}")
            with col_l2:
                if st.button(toggle_txt, key=f"law_btn_{idx}", use_container_width=True):
                    st.session_state.expanded_laws[idx] = not is_open
                    st.rerun()
            if is_open:
                st.markdown(
                    f'<div class="license-card"><div class="license-endorsements">{item["text"].replace(chr(10)+chr(10), "<br><br>")}</div></div>',
                    unsafe_allow_html=True,
                )

        st.markdown("#### Related FAQs")
        st.caption("Click a related question to run a search for that inquiry.")
        for f_idx, faq_q in enumerate(RELATED_FAQS):
            if st.button(f"🔎 {faq_q}", key=f"faq_btn_{f_idx}", use_container_width=True):
                st.session_state.submitted_query = faq_q
                st.session_state.query_submitted = True
                st.rerun()

        st.markdown("#### Peer Review Tool")
        peer_btn_label = (
            "▾ Hide Peer Review" if st.session_state.peer_insight_expanded else "▸ Peer Review"
        )
        if st.button(peer_btn_label, key="peer_btn"):
            st.session_state.peer_insight_expanded = not st.session_state.peer_insight_expanded
            st.rerun()

        if st.session_state.peer_insight_expanded:
            st.markdown(
                '<div class="license-card">'
                f'<div class="license-title">{PEER_INSIGHT_DATA["summary"]}</div>'
                f'<div class="license-endorsements">'
                f'<b>Licenses Held in Colorado:</b> {PEER_INSIGHT_DATA["licenses_held"]}<br>'
                f'<b>Brands Registered in Colorado:</b> {PEER_INSIGHT_DATA["brands_registered"]}'
                f"</div>"
                "</div>",
                unsafe_allow_html=True,
            )


# ==============================================================================
# TAB 2: BEVERAGE TM MONITORING
# ==============================================================================
elif st.session_state.active_left_tab == "Beverage TM Monitoring":
    st.subheader("Beverage Trademark Monitoring")
    st.caption("Monitor beverage marks across CBL and LBL tracks and review saved monitoring reports.")

    col_t1, col_t2, col_t3, col_t4 = st.columns([1, 1, 1, 2.2])
    with col_t1:
        if st.button("All", use_container_width=True):
            st.session_state.tm_track_filter = "All"
            st.rerun()
    with col_t2:
        if st.button("CBL", use_container_width=True):
            st.session_state.tm_track_filter = "CBL"
            st.rerun()
    with col_t3:
        if st.button("LBL", use_container_width=True):
            st.session_state.tm_track_filter = "LBL"
            st.rerun()
    with col_t4:
        tm_search = st.text_input(
            "Search mark, client, docket or goods",
            value="",
            label_visibility="collapsed",
            placeholder="Search mark, client, docket or goods...",
        )

    col_r1, col_r2 = st.columns([2.0, 1.2])
    with col_r1:
        st.session_state.tm_lookback = st.selectbox(
            "Look back window",
            ["3 months (100 days)", "6 months (180 days)", "12 months (365 days)"],
            index=["3 months (100 days)", "6 months (180 days)", "12 months (365 days)"].index(
                st.session_state.tm_lookback
            ),
        )
    with col_r2:
        st.write("")
        if st.button("Run monitoring", type="primary", use_container_width=True):
            st.success(f"Monitoring sweep queued for window: {st.session_state.tm_lookback}.")

    filtered_tm = [
        row
        for row in TM_MONITORING_ROWS
        if (st.session_state.tm_track_filter == "All" or row["Track"] == st.session_state.tm_track_filter)
        and (
            not tm_search.strip()
            or tm_search.strip().lower() in row["Mark"].lower()
            or tm_search.strip().lower() in row["Client"].lower()
            or tm_search.strip().lower() in row["Goods"].lower()
            or tm_search.strip().lower() in row["Docket"].lower()
        )
    ]

    st.dataframe(pd.DataFrame(filtered_tm), use_container_width=True, hide_index=True)


# ==============================================================================
# TAB 3: DATABASE REGISTRY
# ==============================================================================
elif st.session_state.active_left_tab == "Database Registry":
    st.subheader("Company & Regulatory Database Registry")
    st.caption("Search linked permits, brand registrations, and franchise records across jurisdictions.")

    col_m1, col_m2, col_m3, col_m4 = st.columns(4)
    col_m1.metric("Linked Companies", "184,370")
    col_m2.metric("Federal (TTB) Records", "84,689")
    col_m3.metric("Colorado Permits", "20,427")
    col_m4.metric("Virginia Permits", "69,257")

    with st.form("registry_search_form", clear_on_submit=False):
        col_q1, col_q2 = st.columns([3.8, 1.0])
        with col_q1:
            reg_input = st.text_input(
                "License number, registration, company name or company ID",
                value=st.session_state.registry_query,
                placeholder="e.g. Superhero Brewery or 03-88491-0001...",
            )
        with col_q2:
            st.write("")
            reg_submitted = st.form_submit_button("Search", type="primary", use_container_width=True)

    if reg_submitted:
        st.session_state.registry_query = reg_input.strip()

    q_term = st.session_state.registry_query.lower()
    matched_rows = [
        r
        for r in REGISTRY_ROWS
        if not q_term
        or q_term in r["Company"].lower()
        or q_term in r["Jurisdictions"].lower()
        or q_term in r["Status"].lower()
    ]

    st.dataframe(pd.DataFrame(matched_rows), use_container_width=True, hide_index=True)
