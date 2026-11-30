#!/usr/bin/env python3
import html, re, sys
from pathlib import Path

SITE = "https://stackorigin.tech"

PAGES = {
    "index.html": (
        "StackOrigin | AI Platform for Autonomous Supply Chains",
        "StackOrigin is one AI platform for enterprise supply chains: forecast demand, optimize inventory, orchestrate workflows, and gain real-time shipment visibility.",
    ),
    "platform.html": (
        "The StackOrigin Platform | AI for End-to-End Supply Chains",
        "Explore the StackOrigin platform: AI agents, enterprise-grade security, and integrations that connect every layer of your supply chain, from planning to delivery.",
    ),
    "stackplan.html": (
        "StackPlan | AI Demand Forecasting & Supply Planning",
        "StackPlan uses AI to sharpen demand forecasting and inventory planning, cutting stockouts and excess stock with predictions that learn continuously.",
    ),
    "stacksense.html": (
        "StackSense | Real-Time Demand Sensing & Supply Signals",
        "StackSense turns live supply chain data into early-warning signals, so you can spot demand shifts and disruptions before they reach your operations.",
    ),
    "stackflow.html": (
        "StackFlow | Supply Chain Workflow Orchestration",
        "StackFlow automates and orchestrates supply chain workflows across teams and systems, turning decisions into coordinated action without manual handoffs.",
    ),
    "stackbase.html": (
        "StackBase | Unified Supply Chain Data Foundation",
        "StackBase unifies data from your ERP, WMS, and cloud systems into a single source of truth that powers every decision across the StackOrigin platform.",
    ),
    "stacktrack.html": (
        "StackTrack | Real-Time Shipment Tracking & Visibility",
        "StackTrack delivers end-to-end shipment visibility: monitor orders in transit, predict delays early, and keep customers informed in real time.",
    ),
    "industry-automotive.html": (
        "AI Supply Chain Platform for Automotive | StackOrigin",
        "StackOrigin brings AI-driven planning and visibility to automotive supply chains, helping you de-risk multi-tier sourcing and keep production lines moving.",
    ),
    "industry-electronics.html": (
        "AI Supply Chain Platform for Electronics | StackOrigin",
        "Manage component shortages, long lead times, and demand volatility in electronics manufacturing with StackOrigin's AI-powered supply chain platform.",
    ),
    "industry-fmcg.html": (
        "AI Supply Chain Platform for FMCG & CPG | StackOrigin",
        "StackOrigin helps FMCG brands forecast fast-moving demand, optimize inventory across channels, and keep shelves stocked with AI-driven supply chain planning.",
    ),
    "industry-pharma.html": (
        "AI Supply Chain Platform for Pharma | StackOrigin",
        "StackOrigin brings AI forecasting, compliance, and cold-chain visibility to pharmaceutical supply chains, protecting availability while meeting regulations.",
    ),
    "industry-food.html": (
        "AI Supply Chain Platform for Food & Beverage | StackOrigin",
        "StackOrigin helps food and beverage companies manage perishable inventory, forecast demand, and ensure traceability with an AI-powered supply chain platform.",
    ),
    "industry-textile.html": (
        "AI Supply Chain Platform for Textile & Apparel | StackOrigin",
        "StackOrigin brings AI demand planning and multi-tier supplier visibility to textile and apparel supply chains, reducing lead times and inventory risk.",
    ),
    "blogs.html": (
        "Supply Chain AI Insights & Resources | StackOrigin Blog",
        "Insights, guides, and trends on AI in supply chain management, from demand forecasting to autonomous operations. Read the latest from StackOrigin.",
    ),
    "autonomous-enterprise-supply-chain.html": (
        "Building the Autonomous Enterprise Supply Chain | StackOrigin",
        "What it takes to move from reactive planning to an autonomous enterprise supply chain, and how AI agents make self-driving operations possible.",
    ),
    "d2c-supply-chain.html": (
        "How to Build a D2C Supply Chain That Scales | StackOrigin",
        "Direct-to-consumer brands face unique fulfillment and inventory challenges. How to build a D2C supply chain that scales with demand using AI.",
    ),
    "auto-component-supplychain.html": (
        "Managing the Auto Component Supply Chain with AI | StackOrigin",
        "Multi-tier sourcing, shortages, and lead-time risk make auto component supply chains fragile. How AI brings visibility and control across tiers.",
    ),
    "supply-chain-data-fragmentation.html": (
        "Solving Supply Chain Data Fragmentation | StackOrigin",
        "Disconnected ERP, WMS, and spreadsheet data cripples supply chain decisions. How to unify fragmented data into a single source of truth.",
    ),
    "intelligent-traceability-enterprise-supply-chain.html": (
        "Intelligent Traceability for Supply Chains | StackOrigin",
        "End-to-end traceability is now a compliance and resilience necessity. How intelligent, AI-driven traceability works across enterprise supply chains.",
    ),
    "company.html": (
        "About StackOrigin | Mission, Leadership & Careers",
        "Learn about StackOrigin: our mission to build autonomous supply chains, the team behind the platform, and the roles we're hiring for. Get to know us.",
    ),
    "contact.html": (
        "Contact StackOrigin | Book a Demo",
        "Get in touch with StackOrigin to see the AI supply chain platform in action. Book a demo or talk to our team about your enterprise supply chain needs.",
    ),
}

TITLE_RE = re.compile(r"[ \t]*<title\b[^>]*>.*?</title>\s*", re.IGNORECASE | re.DOTALL)
DESC_RE = re.compile(r'[ \t]*<meta\b[^>]*\bname=["\']description["\'][^>]*>\s*', re.IGNORECASE)
CANON_RE = re.compile(r'[ \t]*<link\b[^>]*\brel=["\']canonical["\'][^>]*>\s*', re.IGNORECASE)
HEAD_OPEN_RE = re.compile(r"<head\b[^>]*>", re.IGNORECASE)

def canonical_for(f):
    return SITE + "/" if f == "index.html" else SITE + "/" + f

def build_block(title, desc, canonical):
    t = html.escape(title)
    d = html.escape(desc, quote=True)
    return ('  <title>' + t + '</title>\n'
            '  <meta name="description" content="' + d + '">\n'
            '  <link rel="canonical" href="' + canonical + '">\n')

def process(path):
    text = path.read_text(encoding="utf-8")
    if not HEAD_OPEN_RE.search(text):
        print("  SKIP " + path.name + ": no <head> found"); return False
    title, desc = PAGES[path.name]
    canonical = canonical_for(path.name)
    text = TITLE_RE.sub("", text)
    text = DESC_RE.sub("", text)
    text = CANON_RE.sub("", text)
    block = build_block(title, desc, canonical)
    text = HEAD_OPEN_RE.sub(lambda m: m.group(0) + "\n" + block, text, count=1)
    path.write_text(text, encoding="utf-8")
    print("  OK   " + path.name); return True

def main():
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
    print("Injecting meta tags into: " + str(root.resolve()) + "\n")
    done = 0; missing = []
    for name in PAGES:
        p = root / name
        if p.exists():
            if process(p): done += 1
        else:
            missing.append(name)
    print("\nUpdated " + str(done) + " file(s).")
    if missing:
        print("Not found (skipped): " + ", ".join(missing))

if __name__ == "__main__":
    main()
