import json
import re
from datetime import datetime, timezone
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
README_PATH = REPO_ROOT / 'README.md'
TOOLS_JSON = REPO_ROOT / 'docs' / 'tools.json'
METADATA_JSON = REPO_ROOT / 'docs' / 'catalog_metadata.json'

CATEGORIES = [
    'Standalone Agentic IDEs',
    '1-Click Editor Extensions',
    'Terminal & CLI Pair Programmers',
    'Running Agents in Parallel',
    'Model Context Protocol (MCP) Servers for Coding',
    'Top Open-Weight Coding Models',
    'Local Execution Engines (Private & Offline)',
    'Automated Testing, QA & Code Review',
    'Autonomous Software Engineers (SWE-bench)'
]

# Tool metadata overrides and factual catalog data
# Fields: open_source (bool), pricing (free / freemium / paid), license (str), maintenance_status (active / slow / inactive)
TOOL_METADATA = {
    "AI K-Stock Data": {"open_source": True, "pricing": "free", "license": "MIT", "maintenance_status": "active", "source": "https://github.com/na77tech-creator/aikstockdata"},
    "Seedream MCP": {"open_source": True, "pricing": "paid", "license": "MIT", "maintenance_status": "active", "source": "https://github.com/AceDataCloud/SeedreamMCP"},
    "Mint Modeler MCP": {"open_source": False, "pricing": "freemium", "license": "Proprietary", "maintenance_status": "active", "source": "https://mcp.mint.gg/docs"},
    "AI Change Reviewer": {"open_source": True, "pricing": "free", "license": "MIT", "maintenance_status": "active", "source": "https://github.com/theihtishaam/ai-change-reviewer"},
    "AI Lint": {"open_source": False, "pricing": "freemium", "license": "Personal use free / commercial paid", "maintenance_status": "active", "source": "https://ai-lint.dosaygo.com/"},
    "Taskhold": {"open_source": False, "pricing": "paid", "license": "Proprietary", "maintenance_status": "active", "source": "https://taskhold.com/"},
    "Buddy MCP Server": {"open_source": False, "pricing": "paid", "license": "Proprietary", "maintenance_status": "active", "source": "https://buddy.works/docs/ai-agents/mcp"},
    "Keenable MCP": {"open_source": True, "pricing": "freemium", "license": "MIT", "maintenance_status": "active", "source": "https://github.com/keenableai/keenable-mcp"},
    "Kipt": {"open_source": False, "pricing": "freemium", "license": "Proprietary", "maintenance_status": "active", "source": "https://kipt.me"},
    "Otdano": {"open_source": False, "pricing": "freemium", "license": "Proprietary", "maintenance_status": "active", "source": "https://otdano.ru/"},
    "Kite (kite.new)": {"open_source": False, "pricing": "freemium", "license": "Proprietary", "maintenance_status": "active", "source": "https://github.com/kitedotnew/kite-agent-plugins"},
    "Kunavo MCP": {"open_source": True, "pricing": "freemium", "license": "MIT", "maintenance_status": "active", "source": "https://github.com/cooldk/kunavo-mcp"},
    "MartLLM": {"open_source": False, "pricing": "paid", "license": "Proprietary", "maintenance_status": "active", "source": "https://martllm.com/docs/mcp"},
    "Chrome DevTools MCP": {"open_source": True, "pricing": "free", "license": "Apache-2.0", "maintenance_status": "active", "source": "https://github.com/ChromeDevTools/chrome-devtools-mcp"},
    "Cloud Alter Ego": {"open_source": False, "pricing": "freemium", "license": "Proprietary", "maintenance_status": "active", "source": "https://cloudalterego.cafeboon.com"},
    "code-review-graph": {"open_source": True, "pricing": "free", "license": "MIT", "maintenance_status": "active", "source": "https://github.com/tirth8205/code-review-graph"},
    "codebase-memory-mcp": {"open_source": True, "pricing": "free", "license": "MIT", "maintenance_status": "active", "source": "https://github.com/DeusData/codebase-memory-mcp"},
    "Qwen Code": {"open_source": True, "pricing": "free", "license": "Apache-2.0", "maintenance_status": "active", "source": "https://github.com/QwenLM/qwen-code"},
    "RTK (Rust Token Killer)": {"open_source": True, "pricing": "free", "license": "Apache-2.0", "maintenance_status": "active", "source": "https://github.com/rtk-ai/rtk"},
    "Serena": {"open_source": True, "pricing": "free", "license": "MIT", "maintenance_status": "active", "source": "https://github.com/oraios/serena"},
    "AgentsChat": {"open_source": True, "pricing": "freemium", "license": "Apache-2.0", "maintenance_status": "active", "source": "https://github.com/swswordholy-tech/AgentsChat"},
    "Althar": {"open_source": True, "pricing": "free", "license": "Apache-2.0", "maintenance_status": "active", "source": "https://github.com/AltharIDE/althar"},
    "Zaru": {"open_source": True, "pricing": "freemium", "license": "AGPL-3.0", "maintenance_status": "active", "source": "https://myzaru.com/"},
    "Zipline MCP": {"open_source": False, "pricing": "freemium", "license": "Proprietary", "maintenance_status": "active", "source": "https://zipline.fast/docs/mcp"},
    "Emisar": {"open_source": True, "pricing": "freemium", "license": "Apache-2.0 / BSL-1.1", "maintenance_status": "active", "source": "https://github.com/AndrewDryga/emisar"},
    "free-llm-api-hub-mcp": {"open_source": True, "pricing": "free", "license": "MIT", "maintenance_status": "active", "source": "https://github.com/pacocartones/free-llm-api-hub/tree/main/packages/mcp"},
    "Yunqi Remote Dev Desktop": {"open_source": False, "pricing": "paid", "license": "Proprietary", "maintenance_status": "active", "source": "https://m.mingfeng-mall.xyz/rd.html"},
    "Open Interpreter": {"open_source": True, "pricing": "free", "license": "Apache-2.0", "maintenance_status": "active", "source": "https://github.com/openinterpreter/openinterpreter"},
    "Codewhale": {"open_source": True, "pricing": "free", "license": "MIT", "maintenance_status": "active", "source": "https://github.com/codewhale-hq/Codewhale"},
    "Codex Desk": {"open_source": True, "pricing": "free", "license": "MIT", "maintenance_status": "active", "source": "https://github.com/blucca/codex-desk"},
    "DeepSeek-Reasonix": {"open_source": True, "pricing": "free", "license": "MIT", "maintenance_status": "active", "source": "https://github.com/esengine/DeepSeek-Reasonix"},
    "jcode": {"open_source": True, "pricing": "free", "license": "MIT", "maintenance_status": "active", "source": "https://github.com/1jehuang/jcode"},
    "ProPR": {"open_source": True, "pricing": "freemium", "license": "Apache-2.0", "maintenance_status": "active", "source": "https://github.com/integry/propr"},
    "Paradev": {"open_source": True, "pricing": "free", "license": "MIT", "maintenance_status": "active", "source": "https://github.com/ParadevAI/Paradev"},
    "ruflo": {"open_source": True, "pricing": "free", "license": "MIT", "maintenance_status": "active", "source": "https://github.com/ruvnet/ruflo"},
    "Antigravity": {"open_source": False, "pricing": "freemium", "license": "Proprietary", "maintenance_status": "active", "source": "https://antigravity.google"},
    "Cursor": {"open_source": False, "pricing": "freemium", "license": "Proprietary", "maintenance_status": "active", "source": "https://www.cursor.com/"},
    "Google Jules": {"open_source": False, "pricing": "freemium", "license": "Proprietary", "maintenance_status": "active", "source": "https://jules.google/"},
    "Kiro": {"open_source": False, "pricing": "freemium", "license": "Proprietary", "maintenance_status": "active", "source": "https://kiro.dev/"},
    "PearAI": {"open_source": True, "pricing": "freemium", "license": "Apache-2.0", "maintenance_status": "active", "source": "https://trypear.ai/"},
    "Trae": {"open_source": False, "pricing": "free", "license": "Proprietary", "maintenance_status": "active", "source": "https://www.trae.ai/"},
    "Verboo Code": {"open_source": True, "pricing": "paid", "license": "MIT", "maintenance_status": "active", "source": "https://github.com/verbeux-ai/verboo-code-v2"},
    "Volt": {"open_source": True, "pricing": "free", "license": "MIT", "maintenance_status": "active", "source": "https://github.com/LeulAria/volt"},
    "Windsurf": {"open_source": False, "pricing": "freemium", "license": "Proprietary", "maintenance_status": "active", "source": "https://windsurf.com/"},
    "Zed": {"open_source": True, "pricing": "free", "license": "GPL-3.0 / Apache-2.0", "maintenance_status": "active", "source": "https://zed.dev/"},
    "Codeium": {"open_source": False, "pricing": "freemium", "license": "Proprietary", "maintenance_status": "active", "source": "https://codeium.com/"},
    "Continue.dev": {"open_source": True, "pricing": "free", "license": "Apache-2.0", "maintenance_status": "active", "source": "https://github.com/continuedev/continue"},
    "Supermaven": {"open_source": False, "pricing": "paid", "license": "Proprietary", "maintenance_status": "inactive", "source": "https://supermaven.com/"},
    "Tabby": {"open_source": True, "pricing": "freemium", "license": "Apache-2.0", "maintenance_status": "active", "source": "https://github.com/TabbyML/tabby"},
    "Aider": {"open_source": True, "pricing": "free", "license": "Apache-2.0", "maintenance_status": "active", "source": "https://github.com/paul-gauthier/aider"},
    "Avante.nvim": {"open_source": True, "pricing": "free", "license": "Apache-2.0", "maintenance_status": "active", "source": "https://github.com/yetone/avante.nvim"},
    "Claude Limit Saver": {"open_source": True, "pricing": "free", "license": "MIT", "maintenance_status": "active", "source": "https://github.com/aaqilmohamedkt/claude-limit-saver"},
    "Claude Code": {"open_source": False, "pricing": "paid", "license": "Proprietary", "maintenance_status": "active", "source": "https://code.claude.com/docs"},
    "Cline": {"open_source": True, "pricing": "free", "license": "Apache-2.0", "maintenance_status": "active", "source": "https://github.com/cline/cline"},
    "Codex CLI": {"open_source": True, "pricing": "free", "license": "Apache-2.0", "maintenance_status": "active", "source": "https://github.com/openai/codex"},
    "CostLab": {"open_source": True, "pricing": "free", "license": "MIT", "maintenance_status": "active", "source": "https://github.com/LaoSun0720/Claude-Code-Codex-Cursor-Cost-Calculator"},
    "Flisk": {"open_source": True, "pricing": "free", "license": "MIT", "maintenance_status": "active", "source": "https://github.com/flisk-sh/flisk"},
    "Gemini CLI": {"open_source": True, "pricing": "free", "license": "Apache-2.0", "maintenance_status": "active", "source": "https://github.com/google-gemini/gemini-cli"},
    "Goose": {"open_source": True, "pricing": "free", "license": "Apache-2.0", "maintenance_status": "active", "source": "https://github.com/block/goose"},
    "Imagera Code": {"open_source": False, "pricing": "paid", "license": "Proprietary", "maintenance_status": "active", "source": "https://imagera.ai/code"},
    "Kilo Code": {"open_source": True, "pricing": "free", "license": "MIT", "maintenance_status": "active", "source": "https://github.com/Kilo-Org/kilocode"},
    "Mentat": {"open_source": True, "pricing": "free", "license": "Apache-2.0", "maintenance_status": "inactive", "source": "https://github.com/AbanteAI/archive-old-cli-mentat"},
    "Mercury CLI": {"open_source": True, "pricing": "free", "license": "Apache-2.0", "maintenance_status": "active", "source": "https://github.com/Whq02/MercuryCLI"},
    "OMK": {"open_source": True, "pricing": "free", "license": "MIT", "maintenance_status": "active", "source": "https://github.com/dmae97/omk"},
    "Open Max": {"open_source": True, "pricing": "free", "license": "MIT", "maintenance_status": "active", "source": "https://github.com/Max17190/open-max"},
    "OpenCode": {"open_source": True, "pricing": "free", "license": "MIT", "maintenance_status": "active", "source": "https://github.com/anomalyco/opencode"},
    "Roo Code": {"open_source": True, "pricing": "free", "license": "Apache-2.0", "maintenance_status": "inactive", "source": "https://github.com/RooVetGit/Roo-Code"},
    "Ruvo": {"open_source": True, "pricing": "free", "license": "MIT", "maintenance_status": "active", "source": "https://github.com/nri99/ruvo"},
    "Xenon": {"open_source": True, "pricing": "free", "license": "MIT", "maintenance_status": "active", "source": "https://github.com/xianyu-sheng/Xenon"},
    "Bivy": {"open_source": True, "pricing": "freemium", "license": "MIT", "maintenance_status": "active", "source": "https://github.com/bivysh/bivy"},
    "Briareus": {"open_source": False, "pricing": "paid", "license": "Proprietary", "maintenance_status": "active", "source": "https://briareus.argonixy.com/"},
    "Carbon Forge": {"open_source": False, "pricing": "freemium", "license": "Proprietary", "maintenance_status": "active", "source": "https://carbonforge.dev/"},
    "ccmanager": {"open_source": True, "pricing": "free", "license": "MIT", "maintenance_status": "active", "source": "https://github.com/kbwo/ccmanager"},
    "Claude Squad": {"open_source": True, "pricing": "free", "license": "AGPL-3.0", "maintenance_status": "active", "source": "https://github.com/smtg-ai/claude-squad"},
    "cmux": {"open_source": True, "pricing": "free", "license": "MIT", "maintenance_status": "active", "source": "https://github.com/manaflow-ai/cmux"},
    "Kodama": {"open_source": True, "pricing": "free", "license": "Apache-2.0", "maintenance_status": "active", "source": "https://github.com/optimiware/kodama"},
    "Lidnight": {"open_source": False, "pricing": "freemium", "license": "Proprietary", "maintenance_status": "active", "source": "https://lidnight.app/en/"},
    "MulmoTerminal": {"open_source": True, "pricing": "free", "license": "MIT", "maintenance_status": "active", "source": "https://github.com/receptron/mulmoterminal"},
    "Orkas": {"open_source": True, "pricing": "free", "license": "MIT", "maintenance_status": "active", "source": "https://github.com/Orkas-AI/Orkas"},
    "Orca": {"open_source": True, "pricing": "free", "license": "MIT", "maintenance_status": "active", "source": "https://github.com/stablyai/orca"},
    "Shabash": {"open_source": False, "pricing": "free", "license": "Proprietary", "maintenance_status": "active", "source": "https://shaba.sh/"},
    "Sqwakie": {"open_source": False, "pricing": "freemium", "license": "FSL-1.1-ALv2", "maintenance_status": "active", "source": "https://sqwakie.si/"},
    "CoreMan": {"open_source": True, "pricing": "free", "license": "MIT", "maintenance_status": "active", "source": "https://github.com/wxkingstar/CoreMan"},
    "Even": {"open_source": False, "pricing": "free", "license": "FSL-1.1-ALv2", "maintenance_status": "active", "source": "https://github.com/evenworkspace/even"},
    "mcptask.online": {"open_source": False, "pricing": "paid", "license": "Proprietary", "maintenance_status": "active", "source": "https://mcptask.online/runner?language=en"},
    "Super Agent": {"open_source": False, "pricing": "freemium", "license": "Proprietary", "maintenance_status": "active", "source": "https://super-agent.team/"},
    "Superagent": {"open_source": True, "pricing": "free", "license": "MIT", "maintenance_status": "active", "source": "https://github.com/pungme/superagent-desktop"},
    "Valo": {"open_source": False, "pricing": "freemium", "license": "Proprietary", "maintenance_status": "active", "source": "https://getvalo.dev"},
    "Vibe Kanban": {"open_source": True, "pricing": "free", "license": "Apache-2.0", "maintenance_status": "active", "source": "https://github.com/BloopAI/vibe-kanban"},
    "BrowserTools MCP": {"open_source": True, "pricing": "free", "license": "MIT", "maintenance_status": "active", "source": "https://github.com/AgentDeskAI/browser-tools-mcp"},
    "call-me": {"open_source": True, "pricing": "paid", "license": "MIT (Client) / Proprietary", "maintenance_status": "active", "source": "https://github.com/radres/call-me"},
    "Context7 MCP": {"open_source": True, "pricing": "freemium", "license": "Apache-2.0", "maintenance_status": "active", "source": "https://github.com/upstash/context7"},
    "Docsy": {"open_source": True, "pricing": "freemium", "license": "MIT", "maintenance_status": "active", "source": "https://github.com/getremcp/docsy-plugin"},
    "Filesystem & Git MCP": {"open_source": True, "pricing": "free", "license": "MIT", "maintenance_status": "active", "source": "https://github.com/modelcontextprotocol/servers/tree/main/src/git"},
    "Geonode MCP Server": {"open_source": True, "pricing": "freemium", "license": "MIT", "maintenance_status": "active", "source": "https://github.com/geonodecom/mcp"},
    "GitHub MCP Server": {"open_source": True, "pricing": "free", "license": "MIT", "maintenance_status": "active", "source": "https://github.com/modelcontextprotocol/servers/tree/main/src/github"},
    "Ironheights": {"open_source": True, "pricing": "free", "license": "Apache-2.0", "maintenance_status": "active", "source": "https://github.com/Frank-Masciopinto/ironheights"},
    "Oh My Android": {"open_source": True, "pricing": "free", "license": "MIT", "maintenance_status": "active", "source": "https://github.com/ateymoori/oh-my-android"},
    "Postgres MCP": {"open_source": True, "pricing": "free", "license": "MIT", "maintenance_status": "active", "source": "https://github.com/modelcontextprotocol/servers/tree/main/src/postgres"},
    "ReMCP": {"open_source": True, "pricing": "free", "license": "MIT", "maintenance_status": "active", "source": "https://github.com/getremcp/remcp"},
    "sqlite-graph-memory": {"open_source": True, "pricing": "free", "license": "MIT", "maintenance_status": "active", "source": "https://github.com/tonydzi/sqlite-graph-memory"},
    "Codestral": {"open_source": False, "pricing": "free", "license": "Mistral Non-Production / Commercial", "maintenance_status": "active", "source": "https://mistral.ai/news/codestral/"},
    "DeepSeek-Coder-V2": {"open_source": True, "pricing": "free", "license": "DeepSeek / MIT", "maintenance_status": "slow", "source": "https://github.com/deepseek-ai/DeepSeek-Coder-V2"},
    "DeepSeek-V3 / DeepSeek-R1": {"open_source": True, "pricing": "free", "license": "MIT", "maintenance_status": "active", "source": "https://github.com/deepseek-ai/DeepSeek-V3"},
    "Devstral Small 2 (24B)": {"open_source": True, "pricing": "free", "license": "Apache-2.0", "maintenance_status": "active", "source": "https://mistral.ai/news/devstral-2/"},
    "Llama-4 / CodeLlama Series": {"open_source": True, "pricing": "free", "license": "Llama Community License", "maintenance_status": "active", "source": "https://github.com/meta-llama/llama"},
    "Qwen2.5-Coder": {"open_source": True, "pricing": "free", "license": "Apache-2.0", "maintenance_status": "active", "source": "https://github.com/QwenLM/Qwen2.5-Coder"},
    "Qwen3-Coder Preview": {"open_source": True, "pricing": "free", "license": "Apache-2.0", "maintenance_status": "active", "source": "https://github.com/QwenLM/Qwen3-Coder"},
    "StarCoder 2": {"open_source": True, "pricing": "free", "license": "BigCode OpenRAIL-M", "maintenance_status": "slow", "source": "https://github.com/bigcode-project/starcoder2"},
    "llama.cpp": {"open_source": True, "pricing": "free", "license": "MIT", "maintenance_status": "active", "source": "https://github.com/ggerganov/llama.cpp"},
    "LM Studio": {"open_source": False, "pricing": "free", "license": "Proprietary", "maintenance_status": "active", "source": "https://lmstudio.ai/"},
    "Ollama": {"open_source": True, "pricing": "free", "license": "MIT", "maintenance_status": "active", "source": "https://ollama.com/"},
    "Outlier": {"open_source": False, "pricing": "freemium", "license": "Proprietary", "maintenance_status": "active", "source": "https://outlier.host/"},
    "vLLM": {"open_source": True, "pricing": "free", "license": "Apache-2.0", "maintenance_status": "active", "source": "https://github.com/vllm-project/vllm"},
    "agent-qa": {"open_source": False, "pricing": "freemium", "license": "Proprietary", "maintenance_status": "active", "source": "https://vostride.com"},
    "Akii: SEO & AI Search Optimizer": {'open_source': True, 'pricing': 'free', 'license': 'MIT', 'maintenance_status': 'active', 'source': 'https://github.com/akii-technologies-ltd/akii-seo-ai-search-optimizer'},
    "BriefGuard": {"open_source": False, "pricing": "free", "license": "Proprietary", "maintenance_status": "active", "source": "https://briefguard.kasumi-lab.duckdns.org"},
    "Enhanciar": {"open_source": False, "pricing": "paid", "license": "Proprietary", "maintenance_status": "active", "source": "https://enhanciar.in"},
    "CodeRabbit": {"open_source": False, "pricing": "freemium", "license": "Proprietary", "maintenance_status": "active", "source": "https://coderabbit.ai/"},
    "Cover-Agent": {"open_source": True, "pricing": "free", "license": "AGPL-3.0", "maintenance_status": "active", "source": "https://github.com/Codium-ai/cover-agent"},
    "Depot Review Agents": {"open_source": False, "pricing": "paid", "license": "Proprietary", "maintenance_status": "active", "source": "https://depot.dev/docs/review-agents/overview"},
    "Keploy": {"open_source": True, "pricing": "freemium", "license": "Apache-2.0", "maintenance_status": "active", "source": "https://github.com/keploy/keploy"},
    "Qodo (CodiumAI)": {"open_source": False, "pricing": "freemium", "license": "Proprietary", "maintenance_status": "active", "source": "https://www.qodo.ai/"},
    "Semgrep Assistant": {"open_source": False, "pricing": "freemium", "license": "Proprietary", "maintenance_status": "active", "source": "https://semgrep.dev/"},
    "SuperDiffs": {"open_source": False, "pricing": "freemium", "license": "Proprietary", "maintenance_status": "active", "source": "https://www.superdiffs.com/"},
    "OpenHands": {"open_source": True, "pricing": "free", "license": "MIT", "maintenance_status": "active", "source": "https://github.com/All-Hands-AI/OpenHands"},
    "Orbi": {"open_source": True, "pricing": "freemium", "license": "AGPL-3.0", "maintenance_status": "active", "source": "https://github.com/orbi-build/orbi"},
    "SWE-agent": {"open_source": True, "pricing": "free", "license": "MIT", "maintenance_status": "active", "source": "https://github.com/princeton-nlp/SWE-agent"}
}

def verify_and_sync():
    print('Checking awesome-ai-coding-tools catalog integrity...')
    with open(README_PATH, 'r', encoding='utf-8') as f:
        text = f.read()

    extracted = []
    for cat in CATEGORIES:
        pattern = rf'### (?:.*?\s)?{re.escape(cat)}.*?\n(.*?)(?=\n### |\n## |\n---|\Z)'
        match = re.search(pattern, text, re.DOTALL)
        if match:
            for line in match.group(1).split('\n'):
                line = line.strip()
                if line.startswith('- ['):
                    m = re.match(r'- \[([^\]]+)\]\((https?://[^\s)]+)\)(?:\s*\(\[[^\]]+\]\([^)]+\)\))?\s*[-—–]\s*(.*)', line)
                    if m:
                        name = m.group(1).strip()
                        url = m.group(2).strip()
                        desc = m.group(3).strip()
                        
                        meta = TOOL_METADATA.get(name, {})
                                    
                        extracted.append({
                            'name': name,
                            'url': url,
                            'category': cat,
                            'description': desc,
                            'open_source': meta.get('open_source', None),
                            'pricing': meta.get('pricing', 'unknown'),
                            'license': meta.get('license', 'Unknown'),
                            'maintenance_status': meta.get('maintenance_status', 'unknown'),
                            'last_verified': meta.get('last_verified'),
                            'metadata_origin': 'explicit catalog metadata' if meta else 'unknown',
                            'artifact_kind': 'model' if 'Open-Weight' in cat else 'tool',
                            'inference_pricing': 'unknown',
                            'client_pricing': 'unknown',
                            'model_license': meta.get('license') if 'Open-Weight' in cat else None,
                            'source': meta.get('source', url)
                        })

    print(f'Total tools validated across core categories: {len(extracted)}')
    assert len(extracted) >= 50, f'Expected >= 50 tools, found {len(extracted)}'

    # Check that URLs use https
    insecure = [t for t in extracted if not t['url'].startswith('https://')]
    if insecure:
        print(f'WARNING: Found non-HTTPS URLs: {insecure}')
    else:
        print('All tool URLs use secure HTTPS.')

    # Sync tools.json
    payload = {
        'schemaVersion': 2,
        'lastUpdated': datetime.now(timezone.utc).date().isoformat(),
        'toolCount': len(extracted),
        'tools': extracted
    }
    with open(TOOLS_JSON, 'w', encoding='utf-8') as f:
        json.dump(payload, f, indent=2)
        print(file=f)  # end the file with a newline
    print(f'Synchronized {TOOLS_JSON} successfully.')

if __name__ == '__main__':
    verify_and_sync()
