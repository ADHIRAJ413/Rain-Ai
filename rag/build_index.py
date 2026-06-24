"""
RAG Pipeline: Chunk PDFs → Embed → Store in FAISS
Run this once after placing PDFs in the data/ folder.
"""
import os
from pathlib import Path

def build_index():
    try:
        from langchain_community.document_loaders import PyPDFLoader
        from langchain.text_splitter import RecursiveCharacterTextSplitter
        from langchain_huggingface import HuggingFaceEmbeddings
        from langchain_community.vectorstores import FAISS
    except ImportError:
        print("❌ Missing packages. Run: pip install langchain-huggingface langchain-community faiss-cpu sentence-transformers pypdf")
        return

    data_dir = Path("data")
    pdf_files = list(data_dir.glob("*.pdf"))

    if not pdf_files:
        print("⚠️  No PDFs found in data/ folder.")
        print("   Download and place these PDFs in data/:")
        print("   - IS 15797:2008 (BIS Rainwater Harvesting Standard)")
        print("   - CPHEEO Manual on Rainwater Harvesting")
        print("   - State-level rainwater harvesting policy")
        _create_sample_text_kb()
        return

    print(f"📄 Found {len(pdf_files)} PDF(s): {[f.name for f in pdf_files]}")

    docs = []
    for pdf in pdf_files:
        loader = PyPDFLoader(str(pdf))
        docs.extend(loader.load())

    print(f"   Loaded {len(docs)} pages total")

    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    chunks = splitter.split_documents(docs)
    print(f"   Split into {len(chunks)} chunks")

    print("🔄 Embedding chunks (this may take a minute)...")
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    db = FAISS.from_documents(chunks, embeddings)
    db.save_local("rag/faiss_index")
    print("✅ FAISS index saved to rag/faiss_index/")


def _create_sample_text_kb():
    """Create a text-based knowledge base as fallback."""
    from langchain.schema import Document
    from langchain.text_splitter import RecursiveCharacterTextSplitter

    try:
        from langchain_huggingface import HuggingFaceEmbeddings
        from langchain_community.vectorstores import FAISS
    except ImportError:
        return

    knowledge = [
        Document(page_content="""IS 15797:2008 — Indian Standard for Rainwater Harvesting.
        The standard recommends a runoff coefficient of 0.75–0.85 for paved rooftops and 0.65–0.75 for tiled rooftops.
        First-flush diverters should be capable of diverting the first 2mm of rainfall per unit catchment area.
        Storage tanks should be at least 2m deep to prevent algae growth and contamination."""),

        Document(page_content="""Tank Materials for Rainwater Storage:
        1. Ferro-cement tanks: Economical, durable, suitable for underground storage up to 10,000L.
        2. HDPE tanks: Lightweight, easy to install, UV-resistant, suitable for above-ground storage.
        3. Reinforced Concrete (RCC) tanks: Best for large-scale storage (>10,000L), long lifespan.
        4. Polypropylene tanks: Cost-effective for small households (<2000L).
        For urban housing societies, underground RCC sumps of 50,000–1,00,000L are recommended."""),

        Document(page_content="""Government Subsidies for Rainwater Harvesting (India):
        Tamil Nadu: Making RWH mandatory since 2001. TWAD Board provides technical assistance.
        Karnataka: BWSSB offers incentives and rebates on water bills for RWH installations.
        Maharashtra: BMC provides up to 5% rebate on property tax for certified RWH systems.
        Delhi: DJB provides technical guidance; installations mandatory for plots >100 sq m.
        Check your State Pollution Control Board or municipal corporation website for current schemes."""),

        Document(page_content="""First-Flush Diverter Standards:
        Per IS 15797, a first-flush diverter must capture the initial 2mm of rainfall per m² of catchment.
        Purpose: Flushes dust, bird droppings, and pollutants collected on the roof between rainfall events.
        Standard design: A pipe 100mm in diameter, 1m long for every 20m² of rooftop.
        After diversion, clean water flows to the storage tank through a filter bed of gravel and sand."""),

        Document(page_content="""Rainwater Quality and Treatment:
        Urban rooftop water quality typically: pH 6.5–7.5, turbidity 5–50 NTU after first-flush removal.
        Treatment levels:
        - Non-potable use (gardening, flushing): Simple sand filter + mesh screen sufficient.
        - Potable use: Multi-stage filtration + disinfection (chlorination or UV) required.
        Regular maintenance: Clean gutters, check filters every monsoon season."""),

        Document(page_content="""Cost Estimation for Rainwater Harvesting Systems (India, 2024):
        Small system (1000–2000L, single household): ₹15,000–₹35,000
        Medium system (5000–10,000L, small society): ₹50,000–₹1,50,000
        Large system (>25,000L, housing complex): ₹2,00,000–₹10,00,000
        Average tanker water cost in Chennai: ₹1,500–₹2,500 per 12,000L tanker.
        Payback period: Typically 3–5 years in water-stressed cities."""),

        Document(page_content="""SDG 6 — Clean Water and Sanitation Targets:
        Target 6.1: Achieve universal access to safe drinking water by 2030.
        Target 6.4: Substantially increase water-use efficiency across all sectors.
        Target 6.6: Protect and restore water-related ecosystems.
        Rainwater harvesting directly contributes to 6.4 by reducing dependence on groundwater
        and surface water sources, and to 6.6 by reducing runoff and urban flooding."""),

        Document(page_content="""Groundwater Recharge through Rainwater Harvesting:
        In addition to storage, percolation pits or recharge wells can replenish groundwater.
        CGWB guidelines recommend one recharge pit (1m × 1m × 2m) per 200m² of rooftop.
        Recharge pits should be filled with coarse sand and gravel.
        Cities with declining water tables (Chennai, Hyderabad, Bangalore) have made both storage
        and recharge systems mandatory for new constructions above 300 sq m."""),
    ]

    print("📚 Creating fallback text knowledge base...")
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    db = FAISS.from_documents(knowledge, embeddings)
    db.save_local("rag/faiss_index")
    print("✅ Sample knowledge base created at rag/faiss_index/")
    print("   (Replace with real PDFs for production use)")


if __name__ == "__main__":
    build_index()
