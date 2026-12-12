
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import os
plt.rcParams["font.family"]="DejaVu Sans"
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","assets","images")
os.makedirs(OUT,exist_ok=True)
DPI=190
C=dict(ink="#1F2937",muted="#6B7280",bg="#FFFFFF",blue="#2563EB",lblue="#DBEAFE",teal="#0D9488",lteal="#CCFBF1",
 purple="#7C3AED",lpurple="#EDE9FE",amber="#D97706",lamber="#FEF3C7",rose="#E11D48",lrose="#FFE4E6",green="#16A34A",lgreen="#DCFCE7",gray="#E5E7EB",lgray="#F3F4F6")

def box(ax,x,y,w,h,text,fc,ec,fs=10,bold=False,color=None):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0.02,rounding_size=0.12",fc=fc,ec=ec,lw=1.6))
    ax.text(x+w/2,y+h/2,text,ha="center",va="center",fontsize=fs*1.12,color=color or C["ink"],fontweight="bold" if bold else "normal",wrap=False,linespacing=1.35)
def arrow(ax,x1,y1,x2,y2,color=None):
    ax.add_patch(FancyArrowPatch((x1,y1),(x2,y2),arrowstyle="-|>",mutation_scale=14,lw=1.6,color=color or C["muted"]))
def canvas(w,h,title,sub=None):
    fig=plt.figure(figsize=(w,h),dpi=DPI); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,w*10); ax.set_ylim(0,h*10); ax.axis("off")
    ax.text(5,h*10-5,title,fontsize=17,fontweight="bold",color=C["ink"],va="center")
    if sub: ax.text(5,h*10-9.5,sub,fontsize=10.5,color=C["muted"],va="center")
    return fig,ax
def save(fig,name):
    p=os.path.join(OUT,name); fig.savefig(p,dpi=DPI,facecolor="white"); plt.close(fig); print("saved",p)

# 1 keyword vs semantic vs hybrid
fig,ax=canvas(14,8,"Three ways to search the same question","Question: \"How do I reset my VPN after a password change?\"  (original illustration)")
cols=[("Keyword search (BM25)",C["lblue"],C["blue"],["Split question into words","Match exact words in an\ninverted index","Rank by word counts\n& rarity (BM25)","Finds: docs that say\n\"VPN\" + \"password\""],"+ exact codes, names, IDs\n- misses synonyms\n  (\"remote access login\")"),
 ("Semantic vector search",C["lteal"],C["teal"],["Turn question into an\nembedding (numbers)","Find nearest vectors\nin an ANN index","Rank by meaning\n(cosine similarity)","Finds: \"remote access\nsign-in after credential update\""],"+ understands meaning\n- can miss exact codes\n  like \"ERR-4127\""),
 ("Hybrid + reranking",C["lpurple"],C["purple"],["Run keyword AND\nvector search together","Merge both lists\n(Reciprocal Rank Fusion)","Rerank top ~50 with a\ncross-encoder model","Best of both: exact words\n+ meaning, best results first"],"+ most robust for real apps\n- more moving parts,\n  slightly more latency")]
cw=40; gap=5
for i,(t,lf,ec,steps,note) in enumerate(cols):
    x=5+i*(cw+gap)
    box(ax,x,58,cw,7,t,ec,ec,fs=12,bold=True,color="white")
    ys=[47,36,25,14]
    for j,s in enumerate(steps):
        box(ax,x+3,ys[j],cw-6,8.5,s,lf,ec,fs=10)
        if j<3: arrow(ax,x+cw/2,ys[j],x+cw/2,ys[j+1]+8.5,ec)
    arrow(ax,x+cw/2,58,x+cw/2,55.5,ec)
    ax.text(x+2,10.5,note,fontsize=10,color=C["ink"],va="top",linespacing=1.35)
save(fig,"01-keyword-vs-semantic-hybrid.png")

# 2 index tradeoffs (qualitative heatmap)
import numpy as np
methods=["Brute force\n(flat / exact)","IVF\n(clusters)","HNSW\n(graph)","DiskANN\n(SSD graph)","Quantization\n(PQ / SQ / binary)"]
crit=["Query speed","Recall\n(accuracy)","RAM\nfriendliness","Build / update\nease","Scale\n(100M+ vectors)"]
scores=np.array([[1,5,3,5,1],[3,3,4,3,4],[5,4,1,3,3],[4,4,4,2,5],[4,2,5,3,5]])
labels={1:"Low",2:"Fair",3:"Medium",4:"Good",5:"Best"}
fig=plt.figure(figsize=(13,7.6),dpi=DPI)
ax=fig.add_axes([0.17,0.12,0.62,0.68])
from matplotlib.colors import LinearSegmentedColormap
cm=LinearSegmentedColormap.from_list("t",["#FEE2E2","#FEF3C7","#DCFCE7","#86EFAC"])
ax.imshow(scores,cmap=cm,vmin=1,vmax=5,aspect="auto")
ax.set_xticks(range(5)); ax.set_xticklabels(crit,fontsize=10.5); ax.xaxis.tick_top()
ax.set_yticks(range(5)); ax.set_yticklabels(methods,fontsize=10.5)
for i in range(5):
    for j in range(5):
        ax.text(j,i,labels[scores[i,j]],ha="center",va="center",fontsize=11,fontweight="bold",color=C["ink"])
for s in ax.spines.values(): s.set_visible(False)
ax.set_xticks(np.arange(-.5,5,1),minor=True); ax.set_yticks(np.arange(-.5,5,1),minor=True)
ax.grid(which="minor",color="white",lw=3); ax.tick_params(which="both",length=0)
fig.text(0.03,0.95,"Vector index trade-offs at a glance",fontsize=17,fontweight="bold",color=C["ink"])
fig.text(0.03,0.91,"Qualitative, relative ratings for planning (not benchmark results). Real numbers depend on data, settings and hardware.",fontsize=10,color=C["muted"])
notes=["Use for < ~100K vectors\nor as the 'ground truth'\nwhen measuring recall.","Good balance; needs\ntraining; tune nprobe.","Default in most DBs;\nfast & accurate but\nhungry for RAM.","Keeps most of the graph\non SSD; great for very\nlarge, cost-aware sets.","A compression add-on;\npair with a rescore step\nto win back recall."]
for i,n in enumerate(notes):
    fig.text(0.805,0.745-i*0.136,n,fontsize=8.8,color=C["ink"],va="center",linespacing=1.3)
fig.text(0.805,0.84,"Plain-English note",fontsize=10,fontweight="bold",color=C["ink"])
save(fig,"02-vector-index-tradeoffs.png")

# 3 landscape map
fig,ax=canvas(15,9,"The AI database & data-layer landscape","Five categories used throughout this book  (original illustration; logos intentionally omitted)")
cats=[("1. Operational databases\nwith vector support",C["lblue"],C["blue"],"PostgreSQL + pgvector /\npgvectorscale\nSQL Server 2025 / Azure SQL\nMongoDB Atlas  |  Redis\nYugabyteDB\nDuckDB  |  LanceDB\nsqlite-vec","Add AI search to the\ndatabase you already run"),
 ("2. Search-first &\nhybrid engines",C["lteal"],C["teal"],"Azure AI Search\nElasticsearch\nOpenSearch\nTypesense","Keyword + vector +\nranking in one engine"),
 ("3. Purpose-built\nvector databases",C["lpurple"],C["purple"],"Qdrant  |  Milvus / Zilliz\nWeaviate  |  Pinecone\nChroma  |  Vespa\nturbopuffer\n(FAISS = library)","Vectors first; scale,\nfiltering, multi-tenancy"),
 ("4. Federated AI, graph\n& lakehouse",C["lamber"],C["amber"],"MindsDB / MindsHub\n(query engine)\nNeo4j  |  Microsoft GraphRAG\nDatabricks AI Search\nSnowflake Cortex Search\nDeep Lake","Query data where it lives;\nrelationships; analytics"),
 ("5. Cloud AI platforms",C["lrose"],C["rose"],"Microsoft Foundry\n(Foundry IQ / Agent Service)\nAmazon Bedrock\nGoogle Vertex AI /\nGemini Enterprise","Models + retrieval +\nagents + governance")]
w=27; g=1.8
for i,(t,lf,ec,items,why) in enumerate(cats):
    x=4+i*(w+g)
    box(ax,x,63,w,12,t,ec,ec,fs=11,bold=True,color="white")
    box(ax,x,24,w,36,items,lf,ec,fs=10.2)
    box(ax,x,9,w,12,why,"white",ec,fs=9.4,color=C["ink"])
ax.text(75,4,"Simpler to adopt  <-------------------------------------------------------------->  More platform scope",ha="center",fontsize=9.5,color=C["muted"])
save(fig,"03-ai-database-landscape-map.png")

# 4 mindsdb federated vs ETL
fig,ax=canvas(15,8.4,"Copy everything vs. query in place","Left: classic ETL into one vector store.  Right: a federated query engine (e.g., MindsDB) plus a knowledge base for documents.  (original illustration)")
ax.plot([75,75],[5,70],color=C["gray"],lw=2)
ax.text(37.5,67,"A. Traditional ETL pipeline",ha="center",fontsize=13,fontweight="bold",color=C["blue"])
ax.text(112.5,67,"B. Federated query + knowledge base",ha="center",fontsize=13,fontweight="bold",color=C["amber"])
srcs=["CRM (SaaS)","PostgreSQL","Ticket system","PDFs / SharePoint"]
for i,s in enumerate(srcs):
    y=53-i*12
    box(ax,4,y,18,8,s,C["lgray"],C["muted"],fs=9.5)
    arrow(ax,22,y+4,29,34)
    box(ax,79,y,18,8,s,C["lgray"],C["muted"],fs=9.5)
box(ax,29,26,16,16,"Nightly ETL\njobs: extract,\nchunk, embed",C["lblue"],C["blue"],fs=9.5)
arrow(ax,45,34,51,34)
box(ax,51,26,20,16,"One central\nvector DB\n(copies of all data)",C["lblue"],C["blue"],fs=9.5)
ax.text(5,10.5,"- Data copied & duplicated; can be hours stale\n- Many pipelines to build, secure and monitor\n+ Fast, predictable queries; one place to tune",fontsize=9.3,color=C["ink"],va="top",linespacing=1.4)
for i in range(4):
    y=53-i*12
    arrow(ax,97,y+4,104,34)
box(ax,104,24,22,20,"Federated query\nengine\n(one SQL / MCP\nentry point)",C["lamber"],C["amber"],fs=9.5)
box(ax,104,46,22,9,"Knowledge base\n(docs -> embeddings)",C["lamber"],C["amber"],fs=9)
arrow(ax,115,46,115,44,C["amber"])
box(ax,130,26,15,16,"App or\nAI agent",C["lgreen"],C["green"],fs=10)
arrow(ax,126,34,130,34)
ax.text(80,10.5,"+ Live data; fewer copies; quick to start\n- Query speed depends on slowest source\n- Source permissions must still be enforced",fontsize=9.3,color=C["ink"],va="top",linespacing=1.4)
save(fig,"04-mindsdb-federated-vs-etl.png")

# 5 Foundry architecture
fig,ax=canvas(15.5,9,"Retrieval & security on Microsoft Foundry (reference view)","Data -> retrieval stores -> identity & governance -> models and agents.  Simplified, original illustration; not an official Microsoft diagram.")
layers=[("Data sources",C["lgray"],C["muted"],["SharePoint / OneLake","Blob / ADLS files","Azure SQL / apps","SaaS & APIs"]),
 ("Retrieval stores",C["lteal"],C["teal"],["Azure AI Search\n(Foundry IQ knowledge\nbases: hybrid + semantic\nranker, agentic retrieval)","Cosmos DB for NoSQL\n(DiskANN vectors,\nfull-text, hybrid)","Azure Database for\nPostgreSQL (pgvector,\npg_diskann, azure_ai)"]),
 ("Identity & governance",C["lpurple"],C["purple"],["Microsoft Entra ID\n(users, groups,\nmanaged identities)","Document-level ACL\n/ permission filters","Microsoft Purview\n(labels, DLP, DSPM\nfor AI, audit)"]),
 ("Models & agents",C["lblue"],C["blue"],["Foundry Models\n(chat + embedding\nmodel deployments)","Foundry Agent Service\n(tools, MCP, threads)","Your app / Copilot\n(answers + citations)"])]
lw=33; lg=4.5
for i,(t,lf,ec,items) in enumerate(layers):
    x=4+i*(lw+lg)
    box(ax,x,69,lw,7,t,ec,ec,fs=11.5,bold=True,color="white")
    n=len(items); hh=(60-(n-1)*2.5)/n
    for j,it in enumerate(items):
        y=66-(j+1)*hh-j*2.5
        box(ax,x+1.5,y,lw-3,hh,it,lf,ec,fs=9.2)
    if i<3: arrow(ax,x+lw+0.4,38,x+lw+lg-0.4,38,C["ink"])
ax.text(4,1.8,"Cross-cutting: private endpoints / VNet, Key Vault, Azure Monitor + App Insights tracing, evaluation runs, cost budgets.",fontsize=9.5,color=C["muted"])
save(fig,"05-microsoft-foundry-architecture.png")

# 6 tiers
fig,ax=canvas(15,9.2,"Pick a stack by organization tier","Illustrative planning guide (not hard limits). Start simple; move right only when a real need appears.")
rows=["Typical document\nscale","Team that runs it","Compliance\npressure","Recommended\nstarting stack","Grow into"]
tiers=[("Startup / Small SMB",C["lgreen"],C["green"],["Up to ~1M chunks","1-5 engineers,\nno dedicated ops","Low to moderate\n(basic privacy)","PostgreSQL + pgvector\nor Azure SQL vectors;\nLanceDB / sqlite-vec for local","MindsDB to unify\nSaaS sources;\nmanaged Postgres"]),
 ("Mid-Market",C["lblue"],C["blue"],["~1M - 50M chunks,\nmany tenants","Platform team of\n5-20, some SRE","SOC 2, GDPR,\ncustomer contracts","Hybrid engine (Azure AI\nSearch / OpenSearch) or\nQdrant / Weaviate","Reranking, eval CI,\nzero-downtime\nre-indexing"]),
 ("Enterprise / Regulated",C["lpurple"],C["purple"],["50M+ chunks,\nmany domains","Multiple teams,\ncentral platform","HIPAA, SOX, EU AI Act,\nCRA, data residency","Microsoft Foundry +\nAzure AI Search / Cosmos\nDB DiskANN; Milvus at scale","GraphRAG for linked\ndomains; Purview\ngovernance; FinOps"])]
lx=4; lwid=22; tw=38; tg=2.5; rh=10.5; top=66
for r,lab in enumerate(rows):
    y=top-(r+1)*rh-r*1.5
    box(ax,lx,y,lwid,rh,lab,C["lgray"],C["muted"],fs=9.8,bold=True)
for i,(t,lf,ec,cells) in enumerate(tiers):
    x=lx+lwid+tg+i*(tw+tg)
    box(ax,x,top+1.5,tw,7,t,ec,ec,fs=12,bold=True,color="white")
    for r,cl in enumerate(cells):
        y=top-(r+1)*rh-r*1.5
        box(ax,x,y,tw,rh,cl,lf,ec,fs=9.4)
save(fig,"06-smb-midmarket-enterprise-tiers.png")
