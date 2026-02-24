RSS_FEEDS = [
    # --- Data Center Industry ---
    {"name": "Data Center Dynamics", "url": "https://www.datacenterdynamics.com/en/rss/"},
    {"name": "Data Center Knowledge", "url": "https://www.datacenterknowledge.com/rss.xml"},
    {"name": "Data Centre Review", "url": "https://www.datacentrereview.com/feed/"},
    {"name": "Uptime Institute", "url": "https://journal.uptimeinstitute.com/feed/"},

    # --- AI Infrastructure / Semiconductors / HPC ---
    {"name": "SemiAnalysis", "url": "https://semianalysis.substack.com/feed"},
    {"name": "The Next Platform", "url": "https://www.nextplatform.com/feed/"},
    {"name": "Blocks & Files", "url": "https://blocksandfiles.com/feed/"},
    {"name": "ServeTheHome", "url": "https://www.servethehome.com/feed/"},
    {"name": "The Register DC", "url": "https://www.theregister.com/data_centre/headlines.atom"},
    {"name": "The Register AI", "url": "https://www.theregister.com/software/ai_ml/headlines.atom"},

    # --- Energy & Power Grid ---
    {"name": "Utility Dive", "url": "https://www.utilitydive.com/feeds/news/"},
    {"name": "Latitude Media", "url": "https://www.latitude.media/feed"},
    {"name": "GridBrief", "url": "https://gridbrief.substack.com/feed"},
    {"name": "Canary Media", "url": "https://canary.media/rss"},
    {"name": "Electrek", "url": "https://electrek.co/feed/"},
    {"name": "Power Magazine", "url": "https://www.powermag.com/feed/"},

    # --- Cloud Economics ---
    {"name": "Last Week in AWS", "url": "https://www.lastweekinaws.com/feed/"},
]

# Tier 1: article must match at least one of these to be included.
# Intentionally specific — broad terms like "AI" or "cloud" alone are excluded
# to avoid noise from general-purpose tech/energy publications.
RELEVANCE_KEYWORDS = [
    # Data center infrastructure (specific)
    "data center", "datacenter", "data centre", "datacentre",
    "colocation", "colo facility", "hyperscale",
    "server farm", "compute cluster",
    "power density", "rack density",
    "liquid cooling", "immersion cooling", "direct liquid cooling", "DLC",
    "rear-door heat exchanger", "coolant distribution unit", "CDU",
    "PUE", "power usage effectiveness", "WUE",
    "stranded power", "power capacity", "critical load",
    "hot aisle", "cold aisle", "raised floor",
    "data hall", "white space",

    # AI compute / GPU infrastructure
    "AI infrastructure", "GPU cluster", "GPU farm", "compute farm",
    "training cluster", "inference cluster", "AI factory", "AI campus",
    "H100", "H200", "B100", "B200", "GB200", "NVL72", "NVL36", "GH200",
    "AMD Instinct", "MI300", "MI350", "Intel Gaudi",
    "AWS Trainium", "AWS Inferentia",
    "AI accelerator", "AI chip", "custom silicon",
    "InfiniBand", "RoCE", "NVLink", "network fabric",
    "sovereign AI",

    # Hyperscalers / major operators (in infrastructure context)
    "hyperscaler", "CoreWeave", "Lambda Labs",
    "Equinix", "Digital Realty", "Iron Mountain", "QTS", "CyrusOne",
    "Vantage", "EdgeConneX", "NTT Global", "Flexential",
    "Compass Datacenters",

    # Power / energy for data centers
    "data center power", "data center load", "load growth",
    "nuclear power", "small modular reactor", "SMR",
    "power purchase agreement", "PPA",
    "behind-the-meter", "off-grid power",
    "grid connection", "interconnection queue",
    "demand response", "curtailment",
    "gigawatt", "megawatt campus", "MW campus",

    # Networking / submarine / fiber (infra specific)
    "submarine cable", "dark fiber", "IXP", "internet exchange",
    "cloud on-ramp",

    # GPU networking
    "800GbE", "400GbE", "RDMA", "rail-optimized", "spine-leaf",
    "Ultra Ethernet", "AI networking", "GPU interconnect",

    # Energy efficiency & sustainability
    "energy efficiency", "energy-efficient computing", "green computing",
    "carbon footprint", "Scope 2 emissions", "carbon-free energy",
    "renewable energy certificate", "REC",
    "cooling efficiency", "thermal management",

    # Cloud economics
    "cloud pricing", "cloud cost", "cloud spend", "FinOps",
    "spot instance", "reserved instance", "savings plan",
    "egress fee", "egress cost", "ingress cost",
    "unit economics", "cost per token", "inference cost",
    "cloud waste", "cloud optimization",
]

# Tier 2: boost score for extra-relevant articles
BOOST_KEYWORDS = [
    "data center", "datacenter", "hyperscale", "colocation",
    "SemiAnalysis", "H100", "H200", "B200", "GB200", "NVL72",
    "AI factory", "sovereign AI",
    "liquid cooling", "immersion cooling",
    "nuclear", "SMR", "small modular reactor",
    "CoreWeave", "Equinix", "Digital Realty",
    "data center power", "data center load",
    "Ultra Ethernet", "InfiniBand", "RDMA",
    "FinOps", "inference cost", "cost per token",
    "Scope 2", "carbon-free energy",
]
