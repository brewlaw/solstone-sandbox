import os
import pandas as pd
import streamlit as st

# --- PAGE CONFIGURATION & BRANDING ---
st.set_page_config(
    page_title="Solstone AI | IP & Compliance Engine",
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

    /* Sleeker Sidebar Buttons */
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

    /* Rectangular License & Walkthrough Cards */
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
    .step-banner {
        border-left: 4px solid #e69138;
        border-top: 1px solid #d4cfc0;
        border-right: 1px solid #d4cfc0;
        border-bottom: 1px solid #d4cfc0;
        background-color: #ffffff;
        padding: 12px 16px;
        margin-bottom: 12px;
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

    @media (max-width: 768px) {
        .license-card {
            padding: 12px 14px;
        }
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


# --- MOCK DATA: HOME-STATE FIRST PROFILES + CROSS-BORDER / OUT-OF-STATE FILTERS ---
ENTITIES_DATA = {
    "Superhero Brewery": {
        "company": "Superhero Brewery",
        "hq": "Virginia",
        "type": "Home-State Brewery (VA)",
        "uuid": "ENT-7741-SUPERHERO-VA",
        "default_context": [
            "JURIS - VIRGINIA (VA)",
            "COMMODITY - BEER / MALT BEVERAGE",
            "LICENSE - BREWERY (HOME STATE)",
        ],
        "deadlines": [
            {
                "type": "FILING",
                "severity": "HIGH",
                "text": "COLORADO BRAND & SOLE-SOURCE FILING BEFORE SHIPMENT",
                "action": "Register CO brands/labels and file sole-source proof prior to wholesale shipment",
            },
            {
                "type": "FEDERAL",
                "severity": "NORMAL",
                "text": "TTB BREWER'S NOTICE & COLA VERIFICATION",
                "action": "Confirm active TTB Brewer's Notice and approved COLAs for all shipped SKUs",
            },
        ],
        "licenses": [
            {
                "jurisdiction": "Federal (US)",
                "license_name": "TTB Commercial Brewer's Notice",
                "id_num": "BR-VA-7741",
                "issued": "2020-05-14",
                "expires": "Continuous Bonded",
                "status": "VALID",
                "endorsements": "Commercial Malt Beverage Production & Bottling Under 27 CFR Part 25; Federal COLA Compliance Required",
                "context_tag": "LICENSE - COMMERCIAL BREWER'S NOTICE",
            },
            {
                "jurisdiction": "Virginia (VA)",
                "license_name": "Virginia Brewery License (Home State)",
                "id_num": "VA-BR-44109",
                "issued": "2020-07-01",
                "expires": "2027-07-01",
                "status": "ACTIVE",
                "endorsements": "Base home-state brewery license in Virginia; additional nonresident/out-of-state licenses apply when operating or shipping into another state",
                "context_tag": "LICENSE - BREWERY (HOME STATE)",
            },
            {
                "jurisdiction": "Colorado (CO)",
                "license_name": "Manufacturer - Malt Liquor (Nonresident)",
                "id_num": "CO-NR-90812",
                "issued": "2022-03-10",
                "expires": "2027-03-10",
                "status": "ACTIVE",
                "endorsements": "Additional out-of-state license in Colorado: may solicit orders from licensed Colorado retailers; fulfillment and delivery must go through a licensed in-state Colorado wholesaler",
                "context_tag": "LICENSE - NONRESIDENT MANUFACTURER",
            },
        ],
        "brands": [
            {
                "Brand Name": "Cape Crusher IPA",
                "Class": "Class 032 (Beer)",
                "TTB COLA": "24088001000211",
                "TM Status": "Registered",
                "States Registered": "VA, CO",
            },
            {
                "Brand Name": "Solar Shield Pilsner",
                "Class": "Class 032 (Beer)",
                "TTB COLA": "24112001000509",
                "TM Status": "Pending",
                "States Registered": "VA, CO",
            },
        ],
        "distributors": [
            {
                "Distributor / Wholesaler": "Front Range Distribution",
                "State": "CO",
                "Territory": "Statewide Colorado Fulfillment",
                "Exclusivity": "Licensed Colorado Wholesaler Routing",
                "Agreement": "2022-04-01",
            }
        ],
        "price_postings": [
            {
                "Jurisdiction": "CO LED",
                "Product / SKU": "Cape Crusher IPA (24/12oz Cans)",
                "Filing Status": "Brand & Sole-Source Filed",
                "Case FOB": "$29.00",
                "Effective Date": "2026-06-01",
            }
        ],
        "owners": [
            {
                "Name": "Alex Mercer",
                "Title": "Founder & Managing Member",
                "Equity": "75.0%",
                "Background": "Approved",
            },
            {
                "Name": "Jordan Lee",
                "Title": "Head of Operations",
                "Equity": "25.0%",
                "Background": "Approved",
            },
        ],
    },
    "ABC Winery": {
        "company": "ABC Winery",
        "hq": "Charlottesville, VA",
        "type": "Home-State Winery (VA)",
        "uuid": "ENT-4102-ABCWINERY",
        "default_context": [
            "JURIS - VIRGINIA (VA)",
            "COMMODITY - WINE / VINOUS",
            "LICENSE - WINERY (HOME STATE)",
        ],
        "deadlines": [
            {
                "type": "LICENSE",
                "severity": "NORMAL",
                "text": "ANNUAL WINE SHIPPING & EXCISE SCHEDULE REVIEW",
                "action": "Verify direct and wholesale shipping filings",
            }
        ],
        "licenses": [
            {
                "jurisdiction": "Federal (US)",
                "license_name": "TTB Bonded Winery",
                "id_num": "BW-VA-4102",
                "issued": "2018-03-10",
                "expires": "Continuous Bonded",
                "status": "VALID",
                "endorsements": "Bonded Wine Premises & Bottling Operations; Federal COLA Compliance",
                "context_tag": "LICENSE - BONDED WINERY",
            },
            {
                "jurisdiction": "Virginia (VA)",
                "license_name": "Virginia Winery License (Home State)",
                "id_num": "VA-WN-22014",
                "issued": "2018-04-01",
                "expires": "2027-04-01",
                "status": "ACTIVE",
                "endorsements": "Base home-state winery license in Virginia",
                "context_tag": "LICENSE - WINERY (HOME STATE)",
            },
            {
                "jurisdiction": "Colorado (CO)",
                "license_name": "Winery Direct Shipper's Permit",
                "id_num": "WDS-2020-0192",
                "issued": "2020-11-04",
                "expires": "2027-11-04",
                "status": "ACTIVE",
                "endorsements": "Additional out-of-state permit for direct-to-consumer shipping & wholesale distribution via licensed wholesaler",
                "context_tag": "LICENSE - WINERY DIRECT SHIPPER",
            },
        ],
        "brands": [
            {
                "Brand Name": "Piedmont Reserve Viognier",
                "Class": "Class 033 (Wine)",
                "TTB COLA": "22045001000119",
                "TM Status": "Registered",
                "States Registered": "VA, CO",
            }
        ],
        "distributors": [
            {
                "Distributor / Wholesaler": "Front Range Distribution",
                "State": "CO",
                "Territory": "Colorado Wholesale",
                "Exclusivity": "Designated Wholesaler",
                "Agreement": "2021-01-15",
            }
        ],
        "price_postings": [],
        "owners": [
            {
                "Name": "Eleanor Sterling",
                "Title": "Managing Member",
                "Equity": "100.0%",
                "Background": "Approved",
            }
        ],
    },
    "Zed Distillery": {
        "company": "Zed Distillery",
        "hq": "Richmond, VA",
        "type": "Home-State Distillery (VA)",
        "uuid": "ENT-6729-ZEDDSP",
        "default_context": [
            "JURIS - VIRGINIA (VA)",
            "COMMODITY - SPIRITS",
            "LICENSE - DISTILLERY (HOME STATE)",
        ],
        "deadlines": [],
        "licenses": [
            {
                "jurisdiction": "Federal (US)",
                "license_name": "TTB Distilled Spirits Plant (DSP)",
                "id_num": "DSP-VA-20019",
                "issued": "2019-09-15",
                "expires": "Continuous Bonded",
                "status": "VALID",
                "endorsements": "Distilling, Bottling & Bonded Storage; Federal COLA Compliance",
                "context_tag": "LICENSE - DISTILLED SPIRITS PLANT",
            },
            {
                "jurisdiction": "Virginia (VA)",
                "license_name": "Virginia Distillery License (Home State)",
                "id_num": "VA-DS-10488",
                "issued": "2019-10-01",
                "expires": "2027-10-01",
                "status": "ACTIVE",
                "endorsements": "Base home-state distillery license in Virginia",
                "context_tag": "LICENSE - DISTILLERY (HOME STATE)",
            },
        ],
        "brands": [
            {
                "Brand Name": "Zed Small Batch Rye",
                "Class": "Class 033 (Spirits)",
                "TTB COLA": "21305001000412",
                "TM Status": "Registered",
                "States Registered": "VA",
            }
        ],
        "distributors": [],
        "price_postings": [],
        "owners": [
            {
                "Name": "Marcus Thorne",
                "Title": "Founder",
                "Equity": "100.0%",
                "Background": "Approved",
            }
        ],
    },
    "Wyngman Brewing Co.": {
        "company": "Wyngman Brewing Company LLC",
        "hq": "Denver, CO",
        "type": "Home-State Brewery (CO)",
        "uuid": "ENT-8924-WYNGMAN",
        "default_context": [
            "JURIS - COLORADO (CO)",
            "COMMODITY - BEER / MALT BEVERAGE",
            "LICENSE - BREWERY (HOME STATE)",
        ],
        "deadlines": [
            {
                "type": "LICENSE",
                "severity": "HIGH",
                "text": "COLORADO BREWERY LICENSE RENEWAL & FILING CHECK",
                "action": "Verify annual renewal and brand registrations",
            },
            {
                "type": "TRADEMARK",
                "severity": "CRITICAL",
                "text": "USPTO DEADLINE - WYNGMAN HAZY",
                "action": "Review filing status and response window",
            },
        ],
        "licenses": [
            {
                "jurisdiction": "Federal (US)",
                "license_name": "TTB Commercial Brewer's Notice",
                "id_num": "BR-CO-WYNG-01",
                "issued": "2021-04-12",
                "expires": "Continuous Bonded",
                "status": "VALID",
                "endorsements": "Commercial Brewing Operations & Federal COLA Compliance",
                "context_tag": "LICENSE - COMMERCIAL BREWER'S NOTICE",
            },
            {
                "jurisdiction": "Colorado (CO)",
                "license_name": "Manufacturer - Malt Liquor (Colorado Brewery)",
                "id_num": "03-88491-0001",
                "issued": "2021-06-01",
                "expires": "2027-06-01",
                "status": "ACTIVE",
                "endorsements": "Base Colorado brewery license for in-state manufacturing and approved privileges",
                "context_tag": "LICENSE - BREWERY (HOME STATE)",
            },
        ],
        "brands": [
            {
                "Brand Name": "Wyngman Hazy IPA",
                "Class": "Class 032 (Beer)",
                "TTB COLA": "23100001000122",
                "TM Status": "Registered",
                "States Registered": "CO, VA",
            },
            {
                "Brand Name": "Wyngman Imperial Porter",
                "Class": "Class 032 (Beer)",
                "TTB COLA": "24018001000842",
                "TM Status": "Unregistered",
                "States Registered": "CO",
            },
        ],
        "distributors": [
            {
                "Distributor / Wholesaler": "Front Range Distribution",
                "State": "CO",
                "Territory": "Colorado Distribution",
                "Exclusivity": "Designated Wholesaler",
                "Agreement": "2021-09-01",
            }
        ],
        "price_postings": [],
        "owners": [
            {
                "Name": "Daniel Christopherson",
                "Title": "Managing Partner",
                "Equity": "100.0%",
                "Background": "Approved",
            }
        ],
    },
    "Free Form": {
        "company": "Free Form Exploration (Ad-Hoc Session)",
        "hq": "Custom / Unbound",
        "type": "Free Form Regulatory & IP Sandbox",
        "uuid": "ENT-FREEFORM-UNBOUND",
        "default_context": [
            "JURIS - COLORADO (CO)",
            "COMMODITY - BEER / MALT BEVERAGE",
            "LICENSE - BREWERY (HOME STATE)",
        ],
        "deadlines": [],
        "licenses": [],
        "brands": [],
        "distributors": [],
        "price_postings": [],
        "owners": [],
    },
}

DEFAULT_QUESTION = "Can an out-of-state brewery self-distribute beer directly to licensed retailers in Colorado?"

# Plain-English Concepts Searched (capped at 2 concepts per inquiry)
DEFAULT_CONCEPTS_SEARCHED = [
    "Out-of-state sales & licensing",
    "Self-distribution & wholesale fulfillment",
]

LEGAL_AUTHORITIES = [
    {
        "citation": "C.R.S. § 44-3-407",
        "label": "Wholesaler's license - discrimination in wholesale sales prohibited - rules",
        "text": "A wholesaler's liquor license shall be issued to persons desiring to sell vinous and spirituous liquors or malt liquors at wholesale to licensed retailers. Wholesalers are authorized to purchase alcohol from authorized manufacturers and importers and store, warehouse, transport, and distribute products across designated licensed premises. A wholesaler shall not discriminate in price, discounts, service, or delivery among retailers similarly situated, nor grant unlawful inducements or extensions of credit contrary to statutory allowances. Licensed wholesalers must file price schedules and reports as mandated by the state licensing authority.",
    },
    {
        "citation": "C.R.S. § 44-3-406 (1)",
        "label": "Nonresident manufacturers and importers of malt liquor",
        "text": "A nonresident manufacturer's or importer's license shall be issued to persons operating a brewery or importing malt liquor from outside Colorado who sell or ship malt liquors into Colorado to licensed malt liquor wholesalers. Such out-of-state entities must hold all necessary federal basic permits and comply with state reporting, fee, and excise tax obligations.",
    },
    {
        "citation": "1 CCR 203-2, Regulation 47-924 & Regulation 47-100 (B-C)",
        "label": "Importation and Sole Source of Supply/Brand Registration; Manufacturer & Nonresident Manufacturer Definitions",
        "text": 'Regulation 47-924: No licensed Colorado wholesaler or importer shall import or sell vinous or spirituous liquors or malt liquor unless the brand and supplier have been registered with the Division and designated as an authorized primary source of supply. Suppliers must identify Colorado designated wholesalers authorized to distribute their brands. Regulation 47-100 (B-C): “Manufacturer” means a Colorado licensed brewery, winery, limited winery, distillery, vintner’s restaurant, distillery pub or brew pub as defined by section 44-3-103, C.R.S. “Nonresident manufacturer” means a Colorado licensee that manufactures malt liquor or fermented malt beverages outside the state of Colorado and has been issued a Brewer\'s Notice by the Alcohol and Tobacco Tax and Trade Bureau.',
    },
    {
        "citation": "CO LED DR 8500 (2026) & CDOR Excise 13 & 21",
        "label": "LED Official Fee Schedule - Out-of-State Suppliers; Out-of-State Supplier Exemption from Monthly Reporting",
        "text": "CO LED DR 8500 (2026): Out-of-state suppliers and nonresident manufacturers shipping into Colorado are subject to an initial state application fee of $1,550 and an annual license fee of $300 (Manufacturer/Importer Malt, Vinous, Spirituous). Winery Direct Shipper Permit fee is $100. Sole source fee is $100. New product brand registration fee is $0. CDOR Excise 13 & 21: Nonresident manufacturers and out-of-state suppliers shipping beer, wine, or spirits to licensed Colorado wholesalers are NOT required to file monthly sales reports or follow-up activity returns with the state. The legal burden of submitting monthly excise tax returns (DR 0442 / DR 0445) and reporting quantities received falls exclusively upon the Colorado in-state wholesaler. Out-of-state suppliers are only required to file initial brand registrations and wholesaler designations pursuant to Regulation 47-924.",
    },
]

SHIPPING_REQUIREMENTS = [
    "C.R.S. § 44-3-406 (1): A nonresident manufacturer's or importer's license shall be issued to persons operating a brewery or importing malt liquor from outside Colorado who sell or ship malt liquors into Colorado to licensed malt liquor wholesalers. Such out-of-state entities must hold all necessary federal basic permits and comply with state reporting, fee, and excise tax obligations.",
    "1 CCR 203-2, Regulation 47-924: No licensed Colorado wholesaler or importer shall import or sell vinous or spirituous liquors or malt liquor unless the brand and supplier have been registered with the Division and designated as an authorized primary source of supply. Suppliers must identify Colorado designated wholesalers authorized to distribute their brands.",
    "CO LED DR 8500 (2026): Out-of-state suppliers and nonresident manufacturers shipping into Colorado are subject to an initial state application fee of $1,550 and an annual license fee of $300 (Manufacturer/Importer Malt, Vinous, Spirituous). Winery Direct Shipper Permit fee is $100. Sole source fee is $100. New product brand registration fee is $0.",
    "CDOR Excise 13 & 21: Nonresident manufacturers and out-of-state suppliers shipping beer, wine, or spirits to licensed Colorado wholesalers are NOT required to file monthly sales reports or follow-up activity returns with the state. The legal burden of submitting monthly excise tax returns (DR 0442 / DR 0445) and reporting quantities received falls exclusively upon the Colorado in-state wholesaler. Out-of-state suppliers are only required to file initial brand registrations and wholesaler designations pursuant to Regulation 47-924.",
]

RELATED_FAQS = [
    "What licenses are required for an out-of-state brewery to ship beer into Colorado?",
    "Do out-of-state breweries have to register each beer brand and label in Colorado before shipping?",
    "Who pays Colorado excise taxes and files monthly reports on wholesale beer shipments from out of state?",
    "Can an out-of-state brewery have an in-state representative in Colorado without a separate representative license?",
]

PEER_INSIGHT_DATA = {
    "peer_brewery": "Three Notch'd Brewery",
    "distance_note": "~20 miles away in Virginia",
    "distributor": "Front Range Distribution",
    "summary": "Three Notch'd Brewery (~20 miles away in Virginia) uses Front Range Distribution to ship beer into Colorado.",
    "licenses_held": "Wholesaler - Malt Liquor (C.R.S. § 44-3-407)",
    "brands_registered": "14 active beer brands registered in Colorado",
}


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
if "current_company" not in st.session_state:
    st.session_state.current_company = "Superhero Brewery"
if "nav_section" not in st.session_state:
    st.session_state.nav_section = "WALKTHROUGH"
if "nav_page" not in st.session_state:
    st.session_state.nav_page = "Step-by-Step Inquiry Flow"
if "copilot_open" not in st.session_state:
    st.session_state.copilot_open = False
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
if "chat_history" not in st.session_state:
    st.session_state.chat_history = [
        {
            "role": "assistant",
            "content": (
                "Solstone RagnarBox ready. Concepts searched: "
                "Out-of-state sales & licensing; Self-distribution & wholesale fulfillment."
            ),
        }
    ]
if "review_data" not in st.session_state:
    st.session_state.review_data = pd.DataFrame(
        [
            {
                "Select": True,
                "Source": "USPTO",
                "Matched Mark": "CAPE CRUSHER",
                "Class": "Class 032",
                "Status": "LIVE",
                "Risk Score": 0.78,
                "Attorney Notes": "Review phonetic and class-032 overlap.",
            },
            {
                "Select": False,
                "Source": "TTB COLA",
                "Matched Mark": "SOLAR SHIELD",
                "Class": "Malt Beverage",
                "Status": "ACTIVE",
                "Risk Score": 0.42,
                "Attorney Notes": "",
            },
        ]
    )


# ==============================================================================
# CONTEXT POP-UP MODAL (RAGNARBOX)
# ==============================================================================
@st.dialog("➕ Add Scope Filter")
def add_context_dialog():
    st.markdown("Add a jurisdiction, commodity, license type, or concept filter to the active inquiry scope.")
    col_c1, col_c2 = st.columns([1, 1.5])
    with col_c1:
        category = st.radio("Category", ["Jurisdiction", "Commodity", "License Type", "Concept"])
    with col_c2:
        if category == "Jurisdiction":
            options = [
                "Colorado (CO)",
                "Virginia (VA)",
                "US (Federal / TTB)",
                "California (CA)",
                "Maryland (MD)",
                "Nevada (NV)",
                "New Mexico (NM)",
                "Utah (UT)",
            ]
        elif category == "Commodity":
            options = ["Beer / Malt Beverage", "Wine / Vinous", "Spirits"]
        elif category == "License Type":
            options = [
                "Brewery (Home State)",
                "Nonresident Manufacturer (Out-of-State)",
                "Manufacturer",
                "Wholesaler",
                "Importer",
                "Retailer",
            ]
        else:
            options = [
                "Out-of-state sales & licensing",
                "Self-distribution & wholesale fulfillment",
                "Brand & label registration",
                "Excise tax & reporting",
            ]
        selection = st.selectbox("Options", options)

    if st.button("Add Filter", type="primary", use_container_width=True):
        prefix = "JURIS" if category == "Jurisdiction" else category.upper().replace(" TYPE", "")
        tag = f"{prefix} - {selection.upper()}"
        if tag not in st.session_state.active_context:
            st.session_state.active_context.append(tag)
        st.rerun()


# ==============================================================================
# SIDEBAR NAVIGATION
# ==============================================================================
with st.sidebar:
    logo_path = resolve_logo_path()
    if logo_path:
        st.image(logo_path, use_container_width=True)
    else:
        st.markdown("## ⬡ SOLSTONE.AI")
    st.caption("LegalTech & Regulatory Operating System")
    st.markdown("")

    portfolio_options = [
        "Superhero Brewery",
        "ABC Winery",
        "Zed Distillery",
        "Wyngman Brewing Co.",
        "Free Form",
    ]
    current_idx = (
        portfolio_options.index(st.session_state.current_company)
        if st.session_state.current_company in portfolio_options
        else 0
    )
    selected_company = st.selectbox(
        "Asking Entity / Profile",
        portfolio_options,
        index=current_idx,
    )
    if selected_company != st.session_state.current_company:
        st.session_state.current_company = selected_company
        st.session_state.active_context = ENTITIES_DATA[selected_company]["default_context"].copy()
        st.rerun()

    ragnar_label = (
        "✖ Close Solstone RagnarBox"
        if st.session_state.copilot_open
        else "✨ Launch Solstone RagnarBox"
    )
    if st.button(ragnar_label, type="primary", use_container_width=True):
        st.session_state.copilot_open = not st.session_state.copilot_open
        st.rerun()

    st.markdown("---")

    with st.expander("🧭 INQUIRY WORKFLOW", expanded=(st.session_state.nav_section == "WALKTHROUGH")):
        if st.button("💬 Step-by-Step Inquiry Flow", use_container_width=True):
            st.session_state.nav_section, st.session_state.nav_page = (
                "WALKTHROUGH",
                "Step-by-Step Inquiry Flow",
            )
            st.rerun()

    with st.expander("📊 CORPORATE RECORD (SUMMARY)", expanded=(st.session_state.nav_section == "SUMMARY")):
        if st.button("🏛️ Licenses & Permits", use_container_width=True):
            st.session_state.nav_section, st.session_state.nav_page = "SUMMARY", "Licenses"
            st.rerun()
        if st.button("🏷️ Brands & COLAs", use_container_width=True):
            st.session_state.nav_section, st.session_state.nav_page = "SUMMARY", "Brands"
            st.rerun()
        if st.button("🚚 Franchise Distributors", use_container_width=True):
            st.session_state.nav_section, st.session_state.nav_page = "SUMMARY", "Distributors"
            st.rerun()
        if st.button("💲 Price Postings", use_container_width=True):
            st.session_state.nav_section, st.session_state.nav_page = "SUMMARY", "Price Postings"
            st.rerun()
        if st.button("👥 Cap Table & Owners", use_container_width=True):
            st.session_state.nav_section, st.session_state.nav_page = "SUMMARY", "Owners"
            st.rerun()

    with st.expander("⚖️ IP & TRADEMARK SUITE", expanded=(st.session_state.nav_section == "TOOLS_IP")):
        if st.button("🔍 TM Gap Audit", use_container_width=True):
            st.session_state.nav_section, st.session_state.nav_page = "TOOLS_IP", "TM Audit"
            st.rerun()
        if st.button("🛡️ Clearance Engine", use_container_width=True):
            st.session_state.nav_section, st.session_state.nav_page = "TOOLS_IP", "TM Clearance"
            st.rerun()
        if st.button("📡 Brand Monitoring", use_container_width=True):
            st.session_state.nav_section, st.session_state.nav_page = "TOOLS_IP", "TM Monitoring"
            st.rerun()
        if st.button("👤 Owner Portfolio Status", use_container_width=True):
            st.session_state.nav_section, st.session_state.nav_page = "TOOLS_IP", "Owner Status"
            st.rerun()
        if st.button("📝 Letter of Protest Builder", use_container_width=True):
            st.session_state.nav_section, st.session_state.nav_page = "TOOLS_IP", "LOP Builder"
            st.rerun()
        if st.button("⚠️ TTAB Threat Assessment", use_container_width=True):
            st.session_state.nav_section, st.session_state.nav_page = "TOOLS_IP", "TTAB Threat"
            st.rerun()

    with st.expander("🏢 REGULATORY & SITE SUITE", expanded=(st.session_state.nav_section == "TOOLS_COMPLIANCE")):
        if st.button("📋 360° Company Audit", use_container_width=True):
            st.session_state.nav_section, st.session_state.nav_page = "TOOLS_COMPLIANCE", "Company Audit"
            st.rerun()
        if st.button("🗺️ GIS Site Feasibility", use_container_width=True):
            st.session_state.nav_section, st.session_state.nav_page = "TOOLS_COMPLIANCE", "GIS Site Check"
            st.rerun()
        if st.button("📐 Metes & Bounds Drafter", use_container_width=True):
            st.session_state.nav_section, st.session_state.nav_page = "TOOLS_COMPLIANCE", "Metes Bounds"
            st.rerun()

    with st.expander("📑 AGENCY FORMS", expanded=(st.session_state.nav_section == "FORMS")):
        if st.button("📄 Regulatory Library", use_container_width=True):
            st.session_state.nav_section, st.session_state.nav_page = "FORMS", "Forms Library"
            st.rerun()


# ==============================================================================
# TOP HEADER: ENTITY DROPDOWN + REMOVABLE FILTER BUBBLES + ADD CONTROL
# ==============================================================================
ent = ENTITIES_DATA[st.session_state.current_company]

col_h1, col_h2 = st.columns([3.5, 1.3])
with col_h1:
    st.markdown(f"## {ent['company']}")
    st.caption(f"Origin / HQ: {ent['hq']} | Profile: {ent['type']}")

with col_h2:
    deadline_count = len(ent["deadlines"])
    badge_label = (
        f"⚠️ Action Required ({deadline_count} Deadlines)"
        if deadline_count > 0
        else "✅ No Action Required (0)"
    )
    with st.popover(badge_label, use_container_width=True):
        if deadline_count > 0:
            st.markdown("#### Compliance & Filing Reminders")
            st.caption(f"Active context for {ent['company']}")
            st.markdown("---")
            for d in ent["deadlines"]:
                color = "red" if d["severity"] == "CRITICAL" else ("orange" if d["severity"] == "HIGH" else "blue")
                st.markdown(f":{color}[**{d['text']}**]")
                st.markdown(f"↳ *{d['action']}*")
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
    if st.button("➕ Add", key="top_add_filter_btn"):
        add_context_dialog()

for idx, ctx in enumerate(st.session_state.active_context):
    c_idx = (idx + 1) % 5
    if c_idx == 0 and idx > 0:
        filter_cols = st.columns(5)
    with filter_cols[c_idx]:
        if st.button(f"{ctx} ✕", key=f"top_filter_pill_{idx}"):
            st.session_state.active_context.pop(idx)
            st.rerun()

st.markdown("---")

# ==============================================================================
# MAIN CANVAS VS RAGNARBOX SPLIT
# ==============================================================================
if st.session_state.copilot_open:
    col_workspace, col_chat = st.columns([1.3, 2.7], gap="large")
else:
    col_workspace = st.container()
    col_chat = None

# ==============================================================================
# WORKSPACE CONTENT ROUTER
# ==============================================================================
with col_workspace:
    nav = st.session_state.nav_page
    is_freeform = st.session_state.current_company == "Free Form"

    if nav == "Step-by-Step Inquiry Flow":
        st.subheader("Step-by-Step Compliance Inquiry Flow")
        st.caption(
            "1. Review or adjust home-state / scope filters above (remove with ✕ or add with + Add) → "
            "2. Enter your question and submit → "
            "3. Inspect the plain-English concepts searched, short answer, expandable long answer, expandable rules/regs/guidance, related FAQs, and Peer Review."
        )

        with st.form("inquiry_search_form", clear_on_submit=False):
            query_input = st.text_input(
                "Enter your compliance question",
                value=st.session_state.submitted_query,
                placeholder="Ask a question about licensing, self-distribution, shipping, or brand registration...",
            )
            col_s1, col_s2 = st.columns([1.2, 2.8])
            with col_s1:
                submitted = st.form_submit_button("Submit Question", type="primary", use_container_width=True)
            with col_s2:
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
            if st.button(btn_long_label, key="toggle_long_answer_btn"):
                st.session_state.expand_long_answer = not st.session_state.expand_long_answer
                st.rerun()

            if st.session_state.expand_long_answer:
                st.markdown(
                    '<div class="license-card">'
                    '<div class="license-title">Full Answer &amp; Shipping Requirements</div>'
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
            if st.button(btn_ship_label, key="toggle_shipping_reqs_btn"):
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
                col_l1, col_l2 = st.columns([3.4, 1.3])
                with col_l1:
                    st.markdown(f"**{item['citation']}** — {item['label']}")
                with col_l2:
                    if st.button(toggle_txt, key=f"law_expand_{idx}", use_container_width=True):
                        st.session_state.expanded_laws[idx] = not is_open
                        st.rerun()
                if is_open:
                    st.markdown(
                        f'<div class="license-card"><div class="license-endorsements">{item["text"]}</div></div>',
                        unsafe_allow_html=True,
                    )

            st.markdown("#### Related FAQs")
            st.caption("Click a related question to run a search for that inquiry.")
            for f_idx, faq_q in enumerate(RELATED_FAQS):
                if st.button(f"🔎 {faq_q}", key=f"related_faq_{f_idx}", use_container_width=True):
                    st.session_state.submitted_query = faq_q
                    st.session_state.query_submitted = True
                    st.rerun()

            st.markdown("#### Peer Review Tool")
            peer_btn_label = (
                "▾ Hide Peer Review"
                if st.session_state.peer_insight_expanded
                else "▸ Peer Review"
            )
            if st.button(peer_btn_label, key="peer_review_tool_btn"):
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

    elif nav == "Licenses":
        st.subheader("🏛️ Operational Licenses & Permits Held")
        st.caption("Click Add to Scope next to any license to include its parameters in the active inquiry scope.")

        if is_freeform:
            st.info("Free Form Mode: Add scope filters above or enter a question in Step-by-Step Inquiry Flow.")
        else:
            for idx, lic in enumerate(ent["licenses"]):
                with st.container():
                    col_info, col_scope_action = st.columns([4.2, 1.3], gap="medium")
                    with col_info:
                        st.markdown(
                            f"""
                            <div class="license-card">
                                <div class="license-title">🏛️ {lic['jurisdiction']} — {lic['license_name']}</div>
                                <div class="license-meta">
                                    <b>Permit ID:</b> <code>{lic['id_num']}</code> &nbsp;|&nbsp;
                                    <b>Issued:</b> {lic['issued']} &nbsp;|&nbsp;
                                    <b>Expires:</b> {lic['expires']} &nbsp;|&nbsp;
                                    <b>Status:</b> <b>{lic['status']}</b>
                                </div>
                                <div class="license-endorsements">
                                    <b>Details:</b> {lic['endorsements']}
                                </div>
                            </div>
                            """,
                            unsafe_allow_html=True,
                        )
                    with col_scope_action:
                        st.write("")
                        if st.button("➕ Add to Scope", key=f"add_lic_scope_{idx}_{lic['id_num']}", use_container_width=True):
                            juris_val = lic["jurisdiction"].split(" (")[0].upper()
                            juris_tag = f"JURIS - {juris_val}"
                            lic_tag = lic["context_tag"]
                            for t in (juris_tag, lic_tag):
                                if t not in st.session_state.active_context:
                                    st.session_state.active_context.append(t)
                            st.rerun()

    elif nav == "Brands":
        st.subheader("🏷️ Commercial Brands & Label Approvals (TTB COLAs)")
        if ent["brands"]:
            st.dataframe(pd.DataFrame(ent["brands"]), use_container_width=True, hide_index=True)
        else:
            st.info("No brand records linked for this profile.")

    elif nav == "Distributors":
        st.subheader("🚚 Authorized Wholesalers & Franchise Designations")
        if ent["distributors"]:
            st.dataframe(pd.DataFrame(ent["distributors"]), use_container_width=True, hide_index=True)
        else:
            st.info("No distributor records linked for this profile.")

    elif nav == "Price Postings":
        st.subheader("💲 Wholesale Price Postings & Schedules")
        if ent["price_postings"]:
            st.dataframe(pd.DataFrame(ent["price_postings"]), use_container_width=True, hide_index=True)
        else:
            st.info("No price postings linked for this profile.")

    elif nav == "Owners":
        st.subheader("👥 True Owners & Corporate Officers")
        if ent["owners"]:
            st.dataframe(pd.DataFrame(ent["owners"]), use_container_width=True, hide_index=True)
        else:
            st.info("No owner records linked for this profile.")

    elif nav == "TM Audit":
        st.subheader("🔍 Trademark Audit & IP-Regulatory Gap Evaluator")
        st.info("Set-Difference Engine: compares active commercial brands against USPTO trademark records.")
        if st.button("Run IP Gap Check", type="primary"):
            st.write("Checked commercial brands against USPTO registration status for the active profile.")

    elif nav == "TM Clearance":
        st.subheader("⚖️ Automated Trademark Clearance Engine")
        st.text_input("Proposed Mark", value="CAPE CRUSHER")
        st.text_input("Goods / Services", value="Craft beers and ales in Class 032")
        edited_df = st.data_editor(
            st.session_state.review_data,
            use_container_width=True,
            hide_index=True,
        )
        st.session_state.review_data = edited_df

    elif nav == "TM Monitoring":
        st.subheader("📡 Trademark Brand Surveillance & Monitoring")
        st.dataframe(
            pd.DataFrame(
                [
                    {
                        "Monitored Mark": "CAPE CRUSHER",
                        "Primary Class": "Class 032",
                        "Frequency": "Weekly Sweep",
                        "Status": "Active",
                    }
                ]
            ),
            use_container_width=True,
            hide_index=True,
        )

    elif nav == "Owner Status":
        st.subheader("👤 Instant Owner Status Tool")
        st.text_input("Entity Legal Name", value=ent["company"])
        if st.button("Lookup Marks", type="primary"):
            st.info(f"Displaying registered and pending marks for {ent['company']}.")

    elif nav == "LOP Builder":
        st.subheader("📝 Letter of Protest Generator")
        st.text_input("Prior Registration #", value="97412894")
        st.text_input("Target Serial #", value="99123456")
        if st.button("Draft Protest", type="primary"):
            st.code(
                "Letter of Protest draft prepared for co-pending application review.",
                language="text",
            )

    elif nav == "TTAB Threat":
        st.subheader("⚠️ TTAB / PACER Threat Assessment")
        st.text_input("Opposer Name", value="Sample Opposer")
        if st.button("Assess Threat", type="primary"):
            st.info("Historical opposition and litigation summary generated.")

    elif nav == "Company Audit":
        st.subheader("🏢 Comprehensive 360° Operational Audit")
        if st.button("Run Audit", type="primary"):
            st.dataframe(
                pd.DataFrame(
                    [
                        {"Check": "Federal TTB Notice", "Status": "Active"},
                        {"Check": "State Licensing & Filings", "Status": "Reviewed"},
                        {"Check": "Brand & COLA Alignment", "Status": "Reviewed"},
                    ]
                ),
                use_container_width=True,
                hide_index=True,
            )

    elif nav == "GIS Site Check":
        st.subheader("🗺️ 3-Pillar GIS Site Feasibility")
        st.text_input("Candidate Address", value="1200 N Glebe Rd, Arlington, VA")
        if st.button("Check Site", type="primary"):
            st.dataframe(
                pd.DataFrame(
                    [
                        {"Pillar": "Zoning", "Result": "Permitted / Conditional Check"},
                        {"Pillar": "Buffers", "Result": "Statutory Distance Check"},
                        {"Pillar": "Local / Utility", "Result": "Municipal & Discharge Check"},
                    ]
                ),
                use_container_width=True,
                hide_index=True,
            )

    elif nav == "Metes Bounds":
        st.subheader("📐 Metes & Bounds Legal Description Drafter")
        st.text_input("Premises Address", value="1200 N Glebe Rd, Arlington, VA")
        if st.button("Draft Description", type="primary"):
            st.code("Parcel boundary legal description draft ready for survey review.", language="text")

    elif nav == "Forms Library":
        st.subheader("📑 Regulatory & Intellectual Property Forms Library")
        st.dataframe(
            pd.DataFrame(
                [
                    {"Authority": "TTB", "Form": "TTB F 5130.12", "Title": "Brewer's Notice"},
                    {"Authority": "TTB", "Form": "TTB F 5100.31", "Title": "Application for Label Approval (COLA)"},
                    {"Authority": "Colorado LED", "Form": "DR 8404", "Title": "Colorado Liquor License Renewal"},
                ]
            ),
            use_container_width=True,
            hide_index=True,
        )

# ==============================================================================
# PERSISTENT SOLSTONE RAGNARBOX (RIGHT 2/3 DRAWER)
# ==============================================================================
if col_chat:
    with col_chat:
        st.markdown("### ✨ SOLSTONE RAGNARBOX")
        st.caption(
            "Defaults to your home-state profile and base license. "
            "Use + Add to include another state or an additional nonresident/out-of-state license, or click ✕ to remove a filter."
        )

        rb_cols = st.columns(min(len(st.session_state.active_context) + 1, 5))
        with rb_cols[0]:
            if st.button("➕ Add", key="ragnar_add_filter_btn"):
                add_context_dialog()

        for idx, ctx in enumerate(st.session_state.active_context):
            c_idx = (idx + 1) % 5
            if c_idx == 0 and idx > 0:
                rb_cols = st.columns(5)
            with rb_cols[c_idx]:
                if st.button(f"{ctx} ✕", key=f"ragnar_pill_{idx}"):
                    st.session_state.active_context.pop(idx)
                    st.rerun()

        st.markdown("---")
        chat_box = st.container(height=460)
        for msg in st.session_state.chat_history:
            with chat_box.chat_message(msg["role"]):
                st.markdown(msg["content"])

        if user_prompt := st.chat_input("Ask a compliance or IP question in RagnarBox..."):
            st.session_state.chat_history.append({"role": "user", "content": user_prompt})
            scope_str = (
                " | ".join(st.session_state.active_context)
                if st.session_state.active_context
                else "UNBOUND"
            )
            concepts_str = "; ".join(identify_concepts(user_prompt))
            reply_text = (
                f"**Concepts searched:** {concepts_str}\n\n"
                "**Short answer:** No. Nonresident manufacturer license holders may solicit orders directly from "
                "Colorado retailers, but fulfillment and delivery must go through a licensed in-state Colorado "
                "wholesaler rather than direct self-distribution to retailers.\n\n"
                f"*Active scope: {scope_str} | Entity: {st.session_state.current_company}*"
            )
            st.session_state.chat_history.append({"role": "assistant", "content": reply_text})
            st.rerun()
