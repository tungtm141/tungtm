import sys, os, html
# Sinh sơ đồ tab Cisco Contact Center (VI/EN). Chạy: python3 _scripts/gen-cisco-diagrams.py assets/cisco-cc
OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
INK="#10243A"; MUTED="#455972"; LINE="#C9D7E2"; SIG="#09675F"; SOFT="#DDF2ED"; BG="#F4F7FA"; W="#FFFFFF"
FONT="'Be Vietnam Pro','Segoe UI',Arial,Helvetica,sans-serif"
def esc(s): return html.escape(s, quote=True)

class S:
    def __init__(s, w, h, title, desc):
        s.w, s.h = w, h; s.p=[]
        s.title, s.desc = title, desc
    def add(s, x): s.p.append(x)
    def text(s, x, y, t, size=16, weight=400, fill=INK, anchor="start"):
        s.add(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{esc(t)}</text>')
    def box(s, x, y, w, h, title, lines=(), em=False, tsize=19, lsize=14.5, center=False):
        fill = SOFT if em else W; stroke = SIG if em else LINE
        s.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{fill}" stroke="{stroke}" stroke-width="{2 if em else 1.5}"/>')
        tx = x+w/2 if center else x+16; an = "middle" if center else "start"
        s.text(tx, y+30, title, tsize, 700, INK, an)
        for i,l in enumerate(lines):
            s.text(tx, y+54+i*20, l, lsize, 400, MUTED, an)
    def arrow(s, pts, both=False, dash=False):
        d = "M"+" L".join(f"{a} {b}" for a,b in pts)
        extra = ' stroke-dasharray="6 5"' if dash else ''
        ms = ' marker-start="url(#ah)"' if both else ''
        s.add(f'<path d="{d}" fill="none" stroke="{SIG}" stroke-width="2"{extra} marker-end="url(#ah)"{ms} stroke-linecap="round" stroke-linejoin="round"/>')
    def badge(s, x, y, n):
        s.add(f'<circle cx="{x}" cy="{y}" r="15" fill="{SIG}"/>')
        s.text(x, y+5.5, str(n), 15, 700, W, "middle")
    def save(s, name):
        body = "\n".join(s.p)
        svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {s.w} {s.h}" width="{s.w}" height="{s.h}" role="img" aria-labelledby="t d" font-family="{esc(FONT)}">
<title id="t">{esc(s.title)}</title>
<desc id="d">{esc(s.desc)}</desc>
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="{SIG}"/></marker></defs>
<rect width="{s.w}" height="{s.h}" fill="{BG}"/>
{body}
</svg>
'''
        open(os.path.join(OUT, name), "w", encoding="utf-8").write(svg)

T = {
 "vi": dict(
  src="Sơ đồ tự vẽ, đơn giản hoá từ tài liệu công khai của Cisco. Không phải sơ đồ chính thức của Cisco.",
  a_title="Kiến trúc Cisco Contact Center Enterprise tại chỗ",
  a_desc="Cuộc gọi từ nhà mạng đi qua CUBE vào CVP để chạy IVR. Unified CCE (Router, Logger, PG) quyết định hàng chờ và điện thoại viên, Unified CM điều khiển cuộc gọi. Điện thoại viên làm việc trên Finesse có nhúng CRM; báo cáo qua CUIC và Live Data; chat, email qua ECE; gọi ra qua Outbound Option.",
  cust="Khách hàng", voice="Thoại", voice_l=["Di động, cố định"], dig="Chat, email", dig_l=["Web, ứng dụng"],
  cube_l=["Cổng SIP, kết nối", "trunk nhà mạng"],
  cvp_l=["IVR tự phục vụ, VXML,", "nhận dạng giọng nói, TTS"],
  ece_l=["Chat, email,", "web callback"],
  cce_l=["Router: định tuyến, hàng chờ", "Logger: cấu hình và lịch sử", "PG: nối Unified CM, CVP, ECE"],
  ob="Outbound Option", ob_l=["Quay số predictive,", "progressive, preview"],
  ucm_l=["Điều khiển cuộc gọi,", "điện thoại IP"],
  fin_l=["Màn hình điện thoại viên", "và giám sát viên (web)"],
  cuic_l=["Báo cáo lịch sử", "và thời gian thực"],
  agent="Điện thoại viên", agent_l=["Giám sát viên"],
  crm="CRM, hệ thống lõi", crm_l=["Nhúng qua gadget,", "REST API"],
  b_title="Luồng một cuộc gọi vào trên Cisco CCE",
  b_desc="Bảy bước: khách gọi tổng đài, CUBE chuyển cuộc gọi vào CVP, CVP hỏi Unified CCE Router, khách tự phục vụ trên IVR, Router chọn điện thoại viên phù hợp, cuộc gọi đổ về Finesse kèm thông tin khách, dữ liệu cuộc gọi về CUIC và Live Data.",
  steps=[("Khách gọi tổng đài","Cuộc gọi qua SIP trunk","của nhà mạng vào CUBE"),
         ("Chuyển vào CVP","CUBE chuyển cuộc gọi, CVP","giữ điều khiển phiên SIP"),
         ("CVP hỏi Router","Unified CCE chạy kịch bản","định tuyến theo số gọi đến"),
         ("IVR tự phục vụ","Xác thực, tra cứu, chọn","dịch vụ; tự xử lý nếu đủ"),
         ("Chọn người nhận","Router xét kỹ năng, ngôn ngữ,","phân khúc (Precision Routing)"),
         ("Đổ về Finesse","Màn hình bật thông tin khách","và lịch sử từ CRM"),
         ("Ghi nhận và báo cáo","Dữ liệu vào Logger, CUIC;","Live Data cập nhật tức thời")],
  b_note="Chưa có người rảnh: CVP giữ khách trong hàng chờ, phát nhạc chờ hoặc thông báo.",
  c_title="Các mô hình triển khai Cisco Contact Center",
  c_desc="So sánh bốn lựa chọn: Unified CCE tại chỗ, Packaged CCE tại chỗ, Webex Contact Center Enterprise trên đám mây có tuỳ chọn dedicated instance, và Webex Contact Center đa khách thuê.",
  rows=["Hạ tầng","Quản trị","Phù hợp khi"],
  cols=[("Unified CCE",[["Tại chỗ, doanh nghiệp","tự vận hành"],["Tuỳ biến sâu, nhiều","công cụ chuyên dụng"],["Hệ thống lớn, nhiều site,","tích hợp phức tạp"]]),
        ("Packaged CCE",[["Tại chỗ, cấu hình","đóng gói sẵn"],["Quản trị tập trung trên","một giao diện web"],["Muốn triển khai và","quản trị gọn hơn"]]),
        ("Webex CC Enterprise",[["Đám mây, có tuỳ chọn","dedicated instance"],["Giữ mô hình CCE,","bên cung cấp vận hành"],["Muốn lên cloud nhưng","giữ cách làm việc cũ"]]),
        ("Webex Contact Center",[["Đám mây đa khách thuê","trên nền tảng Webex"],["Một cổng quản trị web,","cập nhật liên tục"],["Ưu tiên tốc độ triển","khai, AI, tính năng mới"]])],
  c_note="Với ngân hàng, tài chính, bảo hiểm: rà vị trí lưu dữ liệu, yêu cầu an toàn thông tin và khả năng tích hợp hệ thống lõi trước khi chọn mô hình.",
  d_title="Kết hợp Webex AI Agent với CCE tại chỗ",
  d_desc="Từ CCE 15, hệ thống tại chỗ kết nối dịch vụ Webex AI trên đám mây qua Cloud Connect. AI Agent tự phục vụ bằng kịch bản hoặc mô hình ngôn ngữ lớn, rồi chuyển điện thoại viên kèm ngữ cảnh. Cần đánh giá ngôn ngữ hỗ trợ và luồng dữ liệu trước khi áp dụng.",
  onp="Tại chỗ · CCE 15", onp_l=["CVP, Router, Finesse","Dữ liệu khách hàng","và hệ thống lõi"],
  cc="Cloud Connect", cc_l=["Kết nối hệ thống tại chỗ", "với dịch vụ đám mây"],
  cloud="Đám mây · Webex AI", cloud_l=["AI Agent Studio: xây, thử,","triển khai agent (low-code)"],
  ag1="Scripted agent", ag1_l=["Luồng hội thoại cố định", "cho tác vụ rõ ràng"],
  ag2="Autonomous agent", ag2_l=["Dùng LLM và API", "cho yêu cầu mở"],
  hand="Chuyển điện thoại viên kèm ngữ cảnh hội thoại",
  chk="Cần đánh giá trước khi bật", chk_l=["Ngôn ngữ hỗ trợ cho kịch bản tiếng Việt","Dữ liệu cuộc gọi nào đi ra đám mây","Phê duyệt an toàn thông tin nội bộ"],
 ),
 "en": dict(
  src="Own diagram, simplified from Cisco public documentation. Not an official Cisco diagram.",
  a_title="On-premises Cisco Contact Center Enterprise architecture",
  a_desc="Carrier calls pass through CUBE into CVP for IVR. Unified CCE (Router, Logger, PG) picks the queue and agent while Unified CM controls the call. Agents work in Finesse with CRM embedded; reporting runs on CUIC and Live Data; chat and email run on ECE; outbound runs on Outbound Option.",
  cust="Customers", voice="Voice", voice_l=["Mobile, landline"], dig="Chat, email", dig_l=["Web, mobile app"],
  cube_l=["SIP gateway to", "carrier trunks"],
  cvp_l=["Self-service IVR, VXML,", "speech recognition, TTS"],
  ece_l=["Chat, email,", "web callback"],
  cce_l=["Router: routing and queuing", "Logger: configuration, history", "PG: links Unified CM, CVP, ECE"],
  ob="Outbound Option", ob_l=["Predictive, progressive,", "preview dialing"],
  ucm_l=["Call control,", "IP phones"],
  fin_l=["Web desktop for agents", "and supervisors"],
  cuic_l=["Historical and", "real-time reporting"],
  agent="Agents", agent_l=["Supervisors"],
  crm="CRM, core systems", crm_l=["Embedded via gadgets,", "REST APIs"],
  b_title="An inbound call on Cisco CCE",
  b_desc="Seven steps: the customer calls, CUBE hands the call to CVP, CVP asks the Unified CCE Router, the customer self-serves in the IVR, the Router picks the right agent, the call reaches Finesse with customer details, and call data flows to CUIC and Live Data.",
  steps=[("Customer calls","The call arrives over the","carrier SIP trunk at CUBE"),
         ("Hand-off to CVP","CUBE passes the call; CVP","keeps SIP session control"),
         ("CVP asks the Router","Unified CCE runs the routing","script for the dialed number"),
         ("IVR self-service","Authenticate, look up, choose","a service; resolve if possible"),
         ("Pick the agent","Router weighs skill, language,","segment (Precision Routing)"),
         ("Call reaches Finesse","Screen pop with customer","details and CRM history"),
         ("Log and report","Data goes to Logger and CUIC;","Live Data updates instantly")],
  b_note="No agent free: CVP holds the caller in queue with music or announcements.",
  c_title="Cisco Contact Center deployment models",
  c_desc="Comparison of four options: on-premises Unified CCE, on-premises Packaged CCE, cloud Webex Contact Center Enterprise with a dedicated instance option, and multi-tenant Webex Contact Center.",
  rows=["Infrastructure","Administration","Best when"],
  cols=[("Unified CCE",[["On-premises, run","by the enterprise"],["Deep customization,","specialist tools"],["Large, multi-site,","complex integrations"]]),
        ("Packaged CCE",[["On-premises, pre-","packaged configuration"],["Central admin in a","single web interface"],["Simpler deployment","and administration"]]),
        ("Webex CC Enterprise",[["Cloud, with a dedicated","instance option"],["CCE model, run","by the provider"],["Move to cloud, keep","existing ways of work"]]),
        ("Webex Contact Center",[["Multi-tenant cloud on","the Webex platform"],["Single web admin portal,","continuous updates"],["Speed to deploy, AI,","newest features first"]])],
  c_note="For banks, finance and insurance: review data location, information security requirements and core-system integration before choosing a model.",
  d_title="Combining Webex AI Agent with on-premises CCE",
  d_desc="From CCE 15, the on-premises system connects to Webex AI cloud services through Cloud Connect. AI Agent handles self-service with scripted flows or large language models, then hands off to an agent with context. Assess language support and data flows first.",
  onp="On-premises · CCE 15", onp_l=["CVP, Router, Finesse","Customer data","and core systems"],
  cc="Cloud Connect", cc_l=["Links on-premises systems", "to cloud services"],
  cloud="Cloud · Webex AI", cloud_l=["AI Agent Studio: build, test,","deploy agents (low-code)"],
  ag1="Scripted agent", ag1_l=["Fixed conversation flows", "for structured tasks"],
  ag2="Autonomous agent", ag2_l=["Uses LLMs and APIs", "for open requests"],
  hand="Hands off to a human agent with conversation context",
  chk="Assess before enabling", chk_l=["Language support for Vietnamese flows","Which call data leaves for the cloud","Internal information security approval"],
 ),
}

for L, t in T.items():
    # A: architecture
    s = S(1200, 700, t["a_title"], t["a_desc"])
    s.text(40, 52, t["a_title"], 26, 700)
    s.box(40, 110, 170, 90, t["voice"], t["voice_l"])
    s.box(40, 400, 170, 90, t["dig"], t["dig_l"])
    s.text(40, 95, t["cust"], 15, 700, SIG)
    s.box(250, 110, 200, 110, "CUBE", t["cube_l"])
    s.box(250, 260, 200, 110, "Unified CVP + VVB", t["cvp_l"])
    s.box(250, 400, 200, 110, "ECE", t["ece_l"])
    s.box(490, 200, 250, 150, "Unified CCE", t["cce_l"], em=True)
    s.box(490, 400, 250, 110, t["ob"], t["ob_l"])
    s.box(780, 110, 190, 110, "Unified CM", t["ucm_l"])
    s.box(780, 260, 190, 110, "Finesse", t["fin_l"])
    s.box(780, 400, 190, 110, "CUIC + Live Data", t["cuic_l"])
    s.box(995, 200, 180, 90, t["agent"], t["agent_l"], tsize=17)
    s.box(995, 330, 180, 110, t["crm"], t["crm_l"], tsize=16.5, lsize=13.5)
    s.arrow([(210,155),(248,155)])
    s.arrow([(350,220),(350,258)])
    s.arrow([(210,445),(248,445)])
    s.arrow([(450,315),(488,300)], both=True)
    s.arrow([(450,455),(488,455)])
    s.arrow([(450,455),(470,455),(470,330),(488,330)], dash=True)
    s.arrow([(615,350),(615,398)], both=True)
    s.arrow([(740,240),(760,240),(760,165),(778,165)], both=True)
    s.arrow([(740,300),(778,300)])
    s.arrow([(740,330),(760,330),(760,455),(778,455)])
    s.arrow([(970,300),(993,260)])
    s.arrow([(970,330),(993,370)], both=True)
    s.arrow([(450,165),(470,165),(470,140),(778,140)], dash=True)
    s.add(f'<line x1="40" y1="580" x2="1160" y2="580" stroke="{LINE}"/>')
    s.text(40, 615, t["src"], 15, 400, MUTED)
    s.text(40, 645, "Unified CCE · Unified CVP · Virtualized Voice Browser (VVB) · Cisco Unified Border Element (CUBE) · Unified CM · Finesse", 14, 400, MUTED)
    s.text(40, 668, "Cisco Unified Intelligence Center (CUIC) · Live Data · Enterprise Chat and Email (ECE) · Outbound Option", 14, 400, MUTED)
    s.save(f"kien-truc-cce-{L}.svg")

    # B: inbound flow
    s = S(1200, 660, t["b_title"], t["b_desc"])
    s.text(40, 52, t["b_title"], 26, 700)
    pos = [(40,100),(330,100),(620,100),(910,100),(910,330),(620,330),(330,330)]
    for i,((x,y),(h1,l1,l2)) in enumerate(zip(pos,t["steps"])):
        s.box(x, y, 250, 140, "", (), em=(i==4))
        s.badge(x+30, y+34, i+1)
        s.text(x+54, y+40, h1, 17.5, 700)
        s.text(x+18, y+82, l1, 14.5, 400, MUTED)
        s.text(x+18, y+104, l2, 14.5, 400, MUTED)
    for a,b in [((290,170),(328,170)),((580,170),(618,170)),((870,170),(908,170))]: s.arrow([a,b])
    s.arrow([(1035,240),(1035,328)])
    s.arrow([(910,400),(872,400)]); s.arrow([(620,400),(582,400)])
    s.box(40, 330, 250, 140, "", ())
    s.text(58, 365, "Queue", 17.5, 700) if L=="en" else s.text(58, 365, "Hàng chờ", 17.5, 700)
    import textwrap
    for i,l in enumerate(textwrap.wrap(t["b_note"], 30)[:5]):
        s.text(58, 392+i*19, l, 13.5, 400, MUTED)
    s.arrow([(910,430),(890,430),(890,500),(165,500),(165,472)], dash=True)
    s.add(f'<line x1="40" y1="560" x2="1160" y2="560" stroke="{LINE}"/>')
    s.text(40, 598, t["src"], 15, 400, MUTED)
    s.save(f"luong-cuoc-goi-{L}.svg")

    # C: deployment models
    s = S(1200, 720, t["c_title"], t["c_desc"])
    s.text(40, 52, t["c_title"], 26, 700)
    x0, cw, y0 = 200, 240, 90
    for j,(name,cells) in enumerate(t["cols"]):
        x = x0 + j*cw
        em = j>=2
        s.add(f'<rect x="{x+6}" y="{y0}" width="{cw-12}" height="56" rx="12" fill="{SOFT if em else W}" stroke="{SIG if em else LINE}" stroke-width="1.5"/>')
        s.text(x+cw/2, y0+35, name, 18, 700, INK, "middle")
        for i,cell in enumerate(cells):
            y = y0+76+i*120
            s.add(f'<rect x="{x+6}" y="{y}" width="{cw-12}" height="104" rx="12" fill="{W}" stroke="{LINE}" stroke-width="1.5"/>')
            for k,l in enumerate(cell):
                s.text(x+cw/2, y+44+k*22, l, 15, 400, MUTED, "middle")
    for i,r in enumerate(t["rows"]):
        s.text(40, y0+76+i*120+58, r, 17, 700, SIG)
    s.text(x0+6, y0+76+3*120+8, ("Tại chỗ" if L=="vi" else "On-premises"), 14, 700, MUTED)
    s.text(x0+2*cw+6, y0+76+3*120+8, ("Đám mây" if L=="vi" else "Cloud"), 14, 700, SIG)
    s.add(f'<line x1="40" y1="580" x2="1160" y2="580" stroke="{LINE}"/>')
    for i,l in enumerate(textwrap.wrap(t["c_note"], 120)):
        s.text(40, 612+i*22, l, 15, 400, INK)
    s.text(40, 680, t["src"], 15, 400, MUTED)
    s.save(f"mo-hinh-trien-khai-{L}.svg")

    # D: hybrid AI
    s = S(1200, 700, t["d_title"], t["d_desc"])
    s.text(40, 52, t["d_title"], 26, 700)
    s.box(40, 120, 300, 160, t["onp"], t["onp_l"])
    s.box(420, 140, 300, 120, t["cc"], t["cc_l"], em=True)
    s.box(780, 100, 380, 120, t["cloud"], t["cloud_l"], em=True)
    s.box(780, 250, 185, 110, t["ag1"], t["ag1_l"], tsize=15.5, lsize=13)
    s.box(975, 250, 185, 110, t["ag2"], t["ag2_l"], tsize=15.5, lsize=13)
    s.arrow([(340,200),(418,200)], both=True)
    s.arrow([(720,200),(750,200),(750,160),(778,160)], both=True)
    s.arrow([(970,360),(970,400),(190,400),(190,282)])
    s.text(585, 390, t["hand"], 15, 600, SIG, "middle")
    s.box(40, 440, 680, 120, t["chk"], (), tsize=17)
    for i,l in enumerate(t["chk_l"]):
        s.add(f'<circle cx="62" cy="{495+i*22-5}" r="4" fill="{SIG}"/>')
        s.text(76, 495+i*22, l, 14.5, 400, MUTED)
    s.add(f'<line x1="40" y1="600" x2="1160" y2="600" stroke="{LINE}"/>')
    s.text(40, 635, t["src"], 15, 400, MUTED)
    s.text(40, 662, "Webex AI Agent for Cisco Contact Center Enterprise 15.0(1)", 14, 400, MUTED)
    s.save(f"ai-agent-hybrid-{L}.svg")
print("ok")
