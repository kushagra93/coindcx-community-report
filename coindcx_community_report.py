from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.colors import HexColor, black, white
from reportlab.lib.units import inch
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    PageBreak, HRFlowable, KeepTogether
)
from reportlab.lib import colors

def build_report():
    doc = SimpleDocTemplate(
        "/Users/kushagrasingh/Development/CoinDCX_Community_Report.pdf",
        pagesize=letter,
        topMargin=0.6*inch,
        bottomMargin=0.6*inch,
        leftMargin=0.75*inch,
        rightMargin=0.75*inch
    )

    styles = getSampleStyleSheet()

    # Custom styles
    styles.add(ParagraphStyle(
        name='CoverTitle', fontSize=28, leading=34,
        textColor=HexColor('#1a1a2e'), alignment=TA_CENTER,
        spaceAfter=6, fontName='Helvetica-Bold'
    ))
    styles.add(ParagraphStyle(
        name='CoverSub', fontSize=14, leading=18,
        textColor=HexColor('#16213e'), alignment=TA_CENTER,
        spaceAfter=4, fontName='Helvetica'
    ))
    styles.add(ParagraphStyle(
        name='SectionHead', fontSize=18, leading=22,
        textColor=HexColor('#0f3460'), spaceAfter=10, spaceBefore=18,
        fontName='Helvetica-Bold'
    ))
    styles.add(ParagraphStyle(
        name='SubHead', fontSize=13, leading=16,
        textColor=HexColor('#1a1a2e'), spaceAfter=6, spaceBefore=10,
        fontName='Helvetica-Bold'
    ))
    styles.add(ParagraphStyle(
        name='Body', fontSize=9.5, leading=13,
        textColor=HexColor('#2d2d2d'), spaceAfter=6,
        fontName='Helvetica', alignment=TA_JUSTIFY
    ))
    styles.add(ParagraphStyle(
        name='BulletCustom', fontSize=9.5, leading=13,
        textColor=HexColor('#2d2d2d'), spaceAfter=3,
        fontName='Helvetica', leftIndent=18, bulletIndent=6
    ))
    styles.add(ParagraphStyle(
        name='Quote', fontSize=9, leading=12,
        textColor=HexColor('#555555'), spaceAfter=6,
        fontName='Helvetica-Oblique', leftIndent=24, rightIndent=24
    ))
    styles.add(ParagraphStyle(
        name='SmallBold', fontSize=9.5, leading=13,
        textColor=HexColor('#1a1a2e'), spaceAfter=3,
        fontName='Helvetica-Bold'
    ))
    styles.add(ParagraphStyle(
        name='Metric', fontSize=10, leading=14,
        textColor=HexColor('#0f3460'), spaceAfter=2,
        fontName='Helvetica-Bold', alignment=TA_CENTER
    ))

    story = []

    # ========== COVER PAGE ==========
    story.append(Spacer(1, 1.5*inch))

    # Accent line
    story.append(HRFlowable(width="60%", thickness=3, color=HexColor('#e94560'), spaceAfter=20))

    story.append(Paragraph("CoinDCX Community", styles['CoverTitle']))
    story.append(Paragraph("Research Report", styles['CoverTitle']))
    story.append(Spacer(1, 10))
    story.append(Paragraph("6-Month Deep Dive | September 2025 - March 2026", styles['CoverSub']))
    story.append(Spacer(1, 6))
    story.append(HRFlowable(width="60%", thickness=3, color=HexColor('#e94560'), spaceAfter=30))

    story.append(Spacer(1, 20))
    story.append(Paragraph('"India Ka Crypto Coach"', styles['CoverSub']))
    story.append(Spacer(1, 8))
    story.append(Paragraph("Telegram Community Analysis", styles['CoverSub']))
    story.append(Paragraph("26,857 Members | 12 Channels | 337,000+ Messages", styles['CoverSub']))

    story.append(Spacer(1, 1.2*inch))

    # Key metrics boxes
    metrics_data = [
        ['26,857', '337,929', '12', '7'],
        ['Members', 'Messages\n(Trader Lounge)', 'Active\nChannels', 'Months\nAnalyzed']
    ]
    metrics_table = Table(metrics_data, colWidths=[1.6*inch]*4)
    metrics_table.setStyle(TableStyle([
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 22),
        ('TEXTCOLOR', (0, 0), (-1, 0), HexColor('#e94560')),
        ('FONTNAME', (0, 1), (-1, 1), 'Helvetica'),
        ('FONTSIZE', (0, 1), (-1, 1), 8),
        ('TEXTCOLOR', (0, 1), (-1, 1), HexColor('#555555')),
        ('TOPPADDING', (0, 0), (-1, -1), 8),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
    ]))
    story.append(metrics_table)

    story.append(Spacer(1, 0.8*inch))
    story.append(Paragraph("Analysis Date: March 24, 2026", ParagraphStyle('date', fontSize=9, textColor=HexColor('#888888'), alignment=TA_CENTER, fontName='Helvetica')))
    story.append(Paragraph("Data Source: Telegram Web | All 12 channels sampled across 7 months", ParagraphStyle('date2', fontSize=8, textColor=HexColor('#aaaaaa'), alignment=TA_CENTER, fontName='Helvetica')))

    story.append(PageBreak())

    # ========== TABLE OF CONTENTS ==========
    story.append(Paragraph("Table of Contents", styles['SectionHead']))
    story.append(HRFlowable(width="100%", thickness=1, color=HexColor('#e94560'), spaceAfter=12))

    toc_items = [
        ("1.", "Executive Summary", "3"),
        ("2.", "Community Architecture & Channel Map", "4"),
        ("3.", "Community DNA: Who Are These People?", "5"),
        ("4.", "6-Month Sentiment Timeline", "6"),
        ("5.", "Channel-by-Channel Deep Dive", "8"),
        ("6.", "Recurring Themes & Pain Points", "12"),
        ("7.", "What the Community Stands For", "14"),
        ("8.", "What Works: Proven Engagement Mechanics", "15"),
        ("9.", "What Doesn't Work: Gaps & Failures", "16"),
        ("10.", "Strategic Recommendations", "17"),
        ("11.", "Risk Signals", "19"),
        ("12.", "Competitive Positioning & Final Verdict", "20"),
    ]
    for num, title, pg in toc_items:
        story.append(Paragraph(f"<b>{num}</b>&nbsp;&nbsp;&nbsp;{title}", ParagraphStyle(
            'toc', fontSize=11, leading=18, fontName='Helvetica', textColor=HexColor('#1a1a2e')
        )))
    story.append(PageBreak())

    # ========== SECTION 1: EXECUTIVE SUMMARY ==========
    story.append(Paragraph("1. Executive Summary", styles['SectionHead']))
    story.append(HRFlowable(width="100%", thickness=1, color=HexColor('#e94560'), spaceAfter=12))

    story.append(Paragraph(
        'The CoinDCX Telegram community ("India Ka Crypto Coach") is a 26,857-member, Hindi-first, '
        'trader-centric ecosystem built around peer learning, gamified engagement, and active admin participation. '
        'Over the 6-month analysis period (September 2025 - March 2026), the community navigated a brutal bear market '
        'that saw portfolios drop 50-70%, multiple coin delistings, and persistent frustration with market manipulation. '
        'Despite this, the community remained remarkably cohesive, with members supporting each other through losses, '
        'sharing trade setups, and maintaining an active late-night trading culture.',
        styles['Body']
    ))
    story.append(Paragraph(
        '<b>Key findings from 6 months of data:</b>',
        styles['Body']
    ))

    findings = [
        "The community is overwhelmingly bearish-to-cautious across the entire period, with brief relief rallies generating excitement but no sustained optimism",
        "BTC price discussions evolved from 65-66K (Sep) to 40-50K fear zone, with current discussions around 63-72K levels",
        "Feature requests have been CONSISTENT for 6+ months: Spot SL tool, advance liquidation alerts, AI-powered insights -- none have been shipped",
        "The0xGoku (admin) is the single most important retention driver -- personally trading, sharing signals, helping at 2-3 AM, revealing he is a 9th grader",
        "Coin delistings have caused measurable financial and emotional damage (Rs 23,724 loss cited, 5 lakh+ total losses), creating trust erosion",
        "The Quiz program drove high engagement (3,100+ messages, Rs 20K reward pools) but has gone dormant since January 2026",
        "Community demographics are surprisingly diverse: 14-year-old traders, female TA analysts, late-night traders, students preparing for exams while trading",
        "Fee complaints and competitor curiosity are emerging retention risks"
    ]
    for f in findings:
        story.append(Paragraph(f"- {f}", styles['BulletCustom']))

    story.append(PageBreak())

    # ========== SECTION 2: COMMUNITY ARCHITECTURE ==========
    story.append(Paragraph("2. Community Architecture & Channel Map", styles['SectionHead']))
    story.append(HRFlowable(width="100%", thickness=1, color=HexColor('#e94560'), spaceAfter=12))

    ch_data = [
        ['Channel', 'Messages', 'Purpose', 'Activity Level'],
        ['Trader Lounge', '337,929', 'Live trading, TA, market debate', 'Extremely Active'],
        ['Flex your PnL', '18,181', 'Profit screenshot sharing', 'Very Active'],
        ['Quiz', '2,219', 'Crypto project quizzes + rewards', 'Dormant (since Dec)'],
        ['WAGMI Wisdom', '1,903', 'Educational deep-dives', 'Sporadic'],
        ['Web3', '1,739', 'DEX alpha, memecoin trends', 'Active'],
        ['Trade Signals', '1,007', 'Structured trade alerts', 'Active'],
        ['Web3 Quiz', '905', 'Web3 project quizzes', 'Dormant (since Jan)'],
        ['Announcements', '203', 'Official product launches', 'Admin-only'],
        ['Scam Alert', '3', 'Anti-scam guidelines', 'Admin-only'],
        ['CoinDCX Blogs', '3', 'Blog link distribution', 'Admin-only'],
        ['Getting Started', '2', 'KYC/onboarding guide', 'Admin-only'],
        ['Welcome', '2', 'Community rules', 'Admin-only'],
    ]
    ch_table = Table(ch_data, colWidths=[1.4*inch, 0.8*inch, 2.4*inch, 1.2*inch])
    ch_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), HexColor('#0f3460')),
        ('TEXTCOLOR', (0, 0), (-1, 0), white),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 8),
        ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 1), (-1, -1), 7.5),
        ('ALIGN', (1, 0), (1, -1), 'CENTER'),
        ('ALIGN', (3, 0), (3, -1), 'CENTER'),
        ('GRID', (0, 0), (-1, -1), 0.5, HexColor('#cccccc')),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [white, HexColor('#f8f8f8')]),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('LEFTPADDING', (0, 0), (-1, -1), 6),
    ]))
    story.append(ch_table)

    story.append(Spacer(1, 12))
    story.append(Paragraph(
        '<b>Funnel Insight:</b> The community has a clear intended funnel (Welcome > Getting Started > Trader Lounge/Web3) '
        'but the middle is almost empty. Getting Started has just 2 messages (a KYC guide). There is no structured '
        'progression from beginner to confident trader.',
        styles['Body']
    ))

    story.append(PageBreak())

    # ========== SECTION 3: COMMUNITY DNA ==========
    story.append(Paragraph("3. Community DNA: Who Are These People?", styles['SectionHead']))
    story.append(HRFlowable(width="100%", thickness=1, color=HexColor('#e94560'), spaceAfter=12))

    story.append(Paragraph("Demographics (Inferred from 6 months of conversation data)", styles['SubHead']))

    demo_data = [
        ['Attribute', 'Finding', 'Evidence'],
        ['Geography', 'Primarily India', 'Hindi-dominant, INR references, DigiLocker KYC, UP/Delhi/Bangalore mentions'],
        ['Language', '60% Hindi, 30% Hinglish, 10% English', 'Code-switching in every conversation thread'],
        ['Age Range', '14 to 35+', '"14years Kid" trading ETH; students prepping exams while trading; working professionals'],
        ['Gender', 'Predominantly male, some female traders', 'Khatija Surani doing price action analysis (Nov 2025)'],
        ['Experience', 'Beginner to Intermediate', 'KYC questions coexist with falling wedge pattern analysis'],
        ['Trading Style', 'Trader-first, not investor', 'Entries, exits, SL, TP dominate -- not long-term holding talk'],
        ['Activity Hours', 'Peak: 10PM - 3AM IST', 'Late-night trading culture, Goku active at 2-3 AM'],
        ['Risk Appetite', '71% want high-risk/high-reward', 'Poll data from Trade Signals channel'],
    ]
    demo_table = Table(demo_data, colWidths=[1.1*inch, 1.8*inch, 3.0*inch])
    demo_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), HexColor('#0f3460')),
        ('TEXTCOLOR', (0, 0), (-1, 0), white),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 8),
        ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 1), (-1, -1), 7.5),
        ('GRID', (0, 0), (-1, -1), 0.5, HexColor('#cccccc')),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [white, HexColor('#f8f8f8')]),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('LEFTPADDING', (0, 0), (-1, -1), 6),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
    ]))
    story.append(demo_table)

    story.append(Spacer(1, 12))
    story.append(Paragraph("Community Personality", styles['SubHead']))
    personality = [
        "<b>Resilient through losses:</b> Members share 50-70% portfolio drawdowns openly, support each other, and keep coming back",
        "<b>Humor as coping mechanism:</b> Bollywood references, emoji floods, and self-deprecating jokes about losses are constant",
        "<b>Admin worship:</b> The0xGoku is treated like a guru -- members wait hours for his replies, follow his signals, and celebrate his wins",
        "<b>Late-night culture:</b> The most meaningful conversations happen between 10 PM and 3 AM IST",
        "<b>IRL meetup desire:</b> Delhi crypto meetup pinned, members asking to meet at CoinDCX branches -- genuine social bonds",
    ]
    for p in personality:
        story.append(Paragraph(f"- {p}", styles['BulletCustom']))

    story.append(PageBreak())

    # ========== SECTION 4: 6-MONTH TIMELINE ==========
    story.append(Paragraph("4. 6-Month Sentiment Timeline", styles['SectionHead']))
    story.append(HRFlowable(width="100%", thickness=1, color=HexColor('#e94560'), spaceAfter=12))

    story.append(Paragraph(
        'This timeline tracks the emotional and market sentiment evolution across the community, based on '
        'actual conversations sampled from each month.',
        styles['Body']
    ))

    # September 2025
    story.append(Paragraph("September 2025 -- Cautious Range-Trading", styles['SubHead']))
    story.append(Paragraph(
        "BTC trading in 65-66K range with minimal movement. Community mood: bored but cautiously optimistic. "
        "SOL entry discussions at 246-248. Key quote from member: 'Ab toh ek do % movement se fark hi ni padta' "
        "(1-2% moves don't even matter anymore). Late-night banter dominates. Members seek guidance from The0xGoku "
        "on short vs long positions.",
        styles['Body']
    ))

    # October 2025
    story.append(Paragraph("October 2025 -- Trump Anxiety & Macro Fear", styles['SubHead']))
    story.append(Paragraph(
        "Trump trade punishment news on Spain. US government shutdown delays CPI data to Oct 24. Whale short "
        "positions tracked. Admin The0xGoku warns BTC could go to 40-50K. Key sentiment: 'trump = dump jab tak "
        "yae rahega tak yehi haal rahega' (Trump = dump, this will continue as long as he's there). Members share "
        "70% portfolio drawdowns. A 9th-grade student (The0xGoku himself) is revealed to be trading while preparing "
        "for Hindi exams -- community amazed at his youth and skill.",
        styles['Body']
    ))

    # November 2025
    story.append(Paragraph("November 2025 -- Manipulation Frustration & Strategy Talk", styles['SubHead']))
    story.append(Paragraph(
        "Market manipulation debates intensify. '7 Oct se abhi tk panauti achuka hai market me' (Bad luck since "
        "Oct 7). Portfolio 50% down complaints widespread. Liquidity shift analysis emerges -- more sophisticated "
        "members debate whether price action is manipulation or natural rotation. Key wisdom post gets 5 "
        "reactions: 'The reason most people face heavy losses is because they don't have a strategy.' Female "
        "trader Khatija Surani shares price action analysis on SOL, adding gender diversity. BTC targets at 93,500 "
        "and 82,400 discussed.",
        styles['Body']
    ))

    # December 2025
    story.append(Paragraph("December 2025 -- Delisting Damage & Year-End Despair", styles['SubHead']))
    story.append(Paragraph(
        "Coin delistings cause real financial damage -- Rs 23,724 loss reported by one user, Rs 5 lakh+ total market "
        "losses by another. 'Crypto is biggest scam hence proved' sentiment emerges. Santa rally hopes: 'jab santa "
        "jag jayenge' (when Santa wakes up). ETF effect discussed as structural driver. Weekend volatility causes "
        "SL hits on TON and AAVE. Fee complaints surface: 'U ppl charging too much in spot trades.' Year-end "
        "verdict: 'Really a frustrating and disgusting year TBH for crypto.' POL Prediction Challenge closed. "
        "TTN Quiz winners announced.",
        styles['Body']
    ))

    story.append(PageBreak())

    # January 2026
    story.append(Paragraph("January 2026 -- Privacy Coin Plays & Relief Rally", styles['SubHead']))
    story.append(Paragraph(
        "ZEC/ZEN/DASH/XMR privacy coin frenzy -- 'tino ka khela ha' (all three are in play). DASH goes 2x from "
        "invalidation point. BTC dominance at 58.95%, alts not pumping despite USDT at 5.75. ETH briefly touches "
        "3,400 then crashes -- members chasing. TCS fires 30,000 employees due to AI -- community discusses AI's "
        "impact on jobs. 14-year-old ('14years Kid') asks about ETH 3,400 target. SOL hold/sell debate. Spot buying "
        "losses: Rs 9,000 invested at 465, sold at 655 due to panic, price later hit 771. EPIC/USDT signal hits TP1. "
        "WOD Quiz winners announced (Jan 20). Welcome guidelines and Scam Alert channels created (Jan 7-9).",
        styles['Body']
    ))

    # February 2026
    story.append(Paragraph("February 2026 -- Meetup Momentum & Fed Watch", styles['SubHead']))
    story.append(Paragraph(
        "Delhi crypto meetup announced (Feb 22) -- first community IRL event. Fed rate decision coverage: 94% odds "
        "of no rate cut. BTC 63K target discussions, falling wedge pattern analysis. IRL meetup interest grows -- "
        "members asking to meet at branches. Feature requests persist: liquidation alerts, AI insights, trade "
        "reports. Spot SL tool demand still unmet after 6 months of asking. New coin listing queries. US Stock & "
        "Index Futures launched (INR-based). Educational poll: 329 votes on 'Learn charts vs Copy trades from "
        "social media.'",
        styles['Body']
    ))

    # March 2026
    story.append(Paragraph("March 2026 -- Options Launch & Withdrawal Survey", styles['SubHead']))
    story.append(Paragraph(
        "Crypto Options launched with Rs 0 trading fees (permanent). Crypto Withdrawals survey on Indian exchanges "
        "-- regulatory awareness growing. BTC discussions around 67-72K. Short/long debates intensify with "
        "structured entry/SL/TP sharing. SOL, ETH, and BTC remain dominant. Web3 channel active with Solana DEX "
        "alpha, PumpFun vs LetsBonk platform migration tracking, and daily structured alpha reports. Community "
        "showing signs of cautious recovery but trust damage from 2025 persists.",
        styles['Body']
    ))

    story.append(PageBreak())

    # ========== SECTION 5: CHANNEL DEEP DIVE ==========
    story.append(Paragraph("5. Channel-by-Channel Deep Dive", styles['SectionHead']))
    story.append(HRFlowable(width="100%", thickness=1, color=HexColor('#e94560'), spaceAfter=12))

    # Trader Lounge
    story.append(Paragraph("Trader Lounge (337,929 messages) -- THE HEARTBEAT", styles['SubHead']))
    tl_points = [
        "<b>BTC dominates all conversations</b> -- price targets evolved from 65K (Sep) to 40-50K fear (Oct-Nov) to 63-72K recovery (Feb-Mar)",
        "<b>ETH secondary</b> -- buy zones at 2,250 and 3,380; brief 3,400 touch caused FOMO",
        "<b>Altcoin futures</b> -- structured trade sharing with Entry/SL/TP format; ESP, ZEC, ZEN, DASH, XMR all traded",
        "<b>Macro awareness growing</b> -- Fed FOMC, CPI delays, Trump policies, Iran tensions, TCS AI layoffs all discussed",
        "<b>Feature requests persistent for 6 months:</b> Spot SL tool, advance liquidation alerts, AI market insights, 3-min chart views",
        "<b>Late-night culture</b> -- most substantive conversations happen 10 PM - 3 AM IST",
        "<b>Admin The0xGoku</b> -- personally trades, helps members at 2-3 AM, revealed as 9th grader, biggest retention driver",
        "<b>Loss sharing is normalized</b> -- 50-70% drawdowns, delisting losses of Rs 23,724, Rs 5 lakh+ discussed openly",
    ]
    for p in tl_points:
        story.append(Paragraph(f"- {p}", styles['BulletCustom']))

    story.append(Spacer(1, 8))

    # Web3
    story.append(Paragraph("Web3 (1,739 messages) -- THE ALPHA LAB", styles['SubHead']))
    w3_points = [
        "<b>Solana ecosystem dominance</b> -- 90%+ of trending DEX tokens are Solana-based",
        "<b>Launchpad tracking</b> -- PumpFun (81% market share) vs LetsBonk (11%, surging +2,091% volume)",
        "<b>Daily structured alpha reports</b> -- launchpad leaderboard, social alpha, trending tokens with MCs, market health metrics",
        "<b>On-chain analysis</b> -- PumpFun deployer data ($79M extracted), liquidity migration patterns tracked",
        "<b>Key pain point</b> -- users unable to sell Web3 tokens for 3+ days (liquidity/rug pull issues)",
        "<b>Admin The0x Goku</b> -- posts rug-pull warnings, liquidity issue explanations, DYOR enforcement",
        "<b>Beginner confusion</b> -- 'How to activate option trading', 'How to check new coin listings' alongside advanced alpha",
    ]
    for p in w3_points:
        story.append(Paragraph(f"- {p}", styles['BulletCustom']))

    story.append(Spacer(1, 8))

    # Trade Signals
    story.append(Paragraph("Trade Signals by The0xGoku (1,007 messages) -- THE SIGNAL ROOM", styles['SubHead']))
    ts_points = [
        "<b>Structured format:</b> Pair, Entry range, TP1/TP2/TP3, SL, DCA level, Leverage, Direction",
        "<b>Direct CoinDCX futures deep-links</b> embedded in every signal for one-tap execution",
        "<b>Poll insight:</b> 71% want high-risk/high-reward setups, 21% prefer safer, 8% want risk-labeled",
        "<b>General trading advice pinned:</b> Book 25-30% at TP1, move SL to entry after TP1",
        "<b>Weekend disclaimer:</b> 'I prefer not to take trades during weekends' -- SL hits on TON/AAVE cited",
        "<b>EPIC/USDT signal</b> -- TP1 hit and finished successfully (Jan 2026)",
    ]
    for p in ts_points:
        story.append(Paragraph(f"- {p}", styles['BulletCustom']))

    story.append(PageBreak())

    # Remaining channels
    story.append(Paragraph("WAGMI Wisdom (1,903 messages) -- THE CLASSROOM", styles['SubHead']))
    ww_points = [
        "<b>Educational deep-dives:</b> Futures vs Spot explainer videos (YouTube), XRP weekly analysis ($3.03 high, $4.80 target)",
        "<b>Project analysis:</b> PumpFun $PUMP ICO breakdown -- tokenomics, institutional plays (DWF Labs, Wintermute)",
        "<b>Content consistency problem:</b> Months-long gaps between posts (July 2025 dates visible in March 2026 view)",
        "<b>CoinDCX blog distribution</b> -- driving traffic but low engagement",
    ]
    for p in ww_points:
        story.append(Paragraph(f"- {p}", styles['BulletCustom']))

    story.append(Spacer(1, 8))

    story.append(Paragraph("Flex your PnL (18,181 messages) -- THE TROPHY WALL", styles['SubHead']))
    fp_points = [
        "<b>CoinDCX app PnL cards</b> with branded #TradeAndWin10L hashtag and WhatsApp share button",
        "<b>High-leverage plays shared:</b> RIVER/USDT +21.48%, QNT/USDT 30x long, 99.46% profit screenshots",
        "<b>Social proof engine:</b> Members celebrate wins with emoji reactions; strong social bonding",
        "<b>Built-in virality:</b> WhatsApp sharing drives organic reach beyond Telegram",
    ]
    for p in fp_points:
        story.append(Paragraph(f"- {p}", styles['BulletCustom']))

    story.append(Spacer(1, 8))

    story.append(Paragraph("Quiz + Web3 Quiz (3,124 combined messages) -- THE ENGAGEMENT ENGINE", styles['SubHead']))
    qz_points = [
        "<b>Format:</b> Hourly questions, 10 lucky winners get token rewards (Rs 20,000 pools)",
        "<b>Tokens covered:</b> $MAPO (cross-chain interoperability), $TTN (real-world asset tokenization), $WOD (Web3 metaverse)",
        "<b>Educational impact:</b> Users write detailed answers about protocols in both Hindi and English",
        "<b>CRITICAL GAP:</b> Both quiz channels dormant since Jan 2026 -- last winner announcement Jan 20",
        "<b>Anti-fraud:</b> Multiple Telegram account detection for quiz abuse prevention",
    ]
    for p in qz_points:
        story.append(Paragraph(f"- {p}", styles['BulletCustom']))

    story.append(Spacer(1, 8))

    story.append(Paragraph("Announcements (203 messages) -- THE OFFICIAL VOICE", styles['SubHead']))
    ann_points = [
        "<b>Product launches:</b> Crypto Options (Rs 0 fees, permanent), US Stock & Index Futures (INR-based, 24x7)",
        "<b>Community surveys:</b> Crypto Withdrawals on Indian Exchanges (Google Forms)",
        "<b>Educational polls:</b> 329 votes on 'Learn charts vs Copy trades'",
        "<b>Quiz winners + rewards:</b> 7-10 working day credit timeline",
        "<b>Banking infrastructure updates:</b> Payment service maintenance notices",
        "<b>POL Prediction Challenge:</b> Opened Dec 7, 2025 then closed",
    ]
    for p in ann_points:
        story.append(Paragraph(f"- {p}", styles['BulletCustom']))

    story.append(Spacer(1, 8))

    story.append(Paragraph("Welcome + Scam Alert + Getting Started -- THE INFRASTRUCTURE", styles['SubHead']))
    infra_points = [
        "<b>Welcome:</b> Clear rules -- no pump/dump, no spam, no referrals, no fake news. DYOR disclaimer",
        "<b>Scam Alert:</b> 'Urgency + secrecy = scam' -- 2FA enforcement, look-alike username warnings, block & report protocol",
        "<b>Getting Started:</b> Only 2 messages (KYC via DigiLocker guide) -- massive expansion opportunity",
        "<b>CoinDCX Blogs:</b> Only 3 messages -- US Stock Futures tutorial, underutilized distribution channel",
    ]
    for p in infra_points:
        story.append(Paragraph(f"- {p}", styles['BulletCustom']))

    story.append(PageBreak())

    # ========== SECTION 6: RECURRING THEMES ==========
    story.append(Paragraph("6. Recurring Themes & Pain Points (6-Month View)", styles['SectionHead']))
    story.append(HRFlowable(width="100%", thickness=1, color=HexColor('#e94560'), spaceAfter=12))

    themes_data = [
        ['Theme', 'Frequency', 'First Seen', 'Still Active?', 'Sample Quote'],
        ['Spot SL tool missing', 'Weekly', 'Sep 2025', 'Yes (Feb 2026)', 'CoinDCX limit lagane deti hai lekin SL ka tool kyu nhi deti'],
        ['Liquidation alerts needed', 'Monthly', 'Feb 2026', 'Yes', 'Liquidate hone se pehle notification mile'],
        ['AI market insights demand', 'Monthly', 'Feb 2026', 'Yes', 'AI ko inbuilt kre jo thoda market insight news de'],
        ['Fee complaints', 'Monthly', 'Dec 2025', 'Yes', 'U ppl charging too much in spot trades'],
        ['Coin delisting losses', 'Event-driven', 'Dec 2025', 'Recurring', 'Total 23724 rupee ka chuna lag gya, Coin delisting me'],
        ['Token selling stuck', 'Weekly', 'Mar 2026', 'Yes', '3 din se mujhe sell karna hai'],
        ['Trump = dump sentiment', 'Oct-Jan', 'Oct 2025', 'Fading', 'Trump = dump jab tak yae rahega'],
        ['Portfolio 50-70% down', 'Daily', 'Oct 2025', 'Jan 2026 peak', 'Bhai 70% down chl rha ab kya 80-90% krwaoge'],
        ['Market manipulation claims', 'Weekly', 'Nov 2025', 'Recurring', 'Crypto is biggest scam hence proved'],
        ['Quiz demand', 'Monthly', 'Feb 2026', 'Yes', 'Bhai quiz wagera nhi honge kya'],
    ]
    themes_table = Table(themes_data, colWidths=[1.2*inch, 0.7*inch, 0.7*inch, 0.7*inch, 2.8*inch])
    themes_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), HexColor('#0f3460')),
        ('TEXTCOLOR', (0, 0), (-1, 0), white),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 7),
        ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 1), (-1, -1), 6.5),
        ('GRID', (0, 0), (-1, -1), 0.5, HexColor('#cccccc')),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [white, HexColor('#f8f8f8')]),
        ('TOPPADDING', (0, 0), (-1, -1), 3),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
        ('LEFTPADDING', (0, 0), (-1, -1), 4),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
    ]))
    story.append(themes_table)

    story.append(PageBreak())

    # ========== SECTION 7: WHAT COMMUNITY STANDS FOR ==========
    story.append(Paragraph("7. What the Community Stands For", styles['SectionHead']))
    story.append(HRFlowable(width="100%", thickness=1, color=HexColor('#e94560'), spaceAfter=12))

    pillars = [
        ("Trader Empowerment (India-First)",
         "CoinDCX positions itself as 'India Ka Crypto Coach' -- not just an exchange, but an educator. "
         "The community reflects this with structured trade signals, weekly analysis, and Hindi-first educational "
         "content. The launch of INR-based US Stock Futures and zero-fee crypto options shows commitment to making "
         "global markets accessible to Indian retail traders."),
        ("DYOR Culture (Do Your Own Research)",
         "Every channel reinforces DYOR. Admins post rug-pull warnings, quiz answers require project research, "
         "trade signals carry disclaimers, and the Scam Alert channel exists specifically to protect members. "
         "This is embedded in daily conversation, not performative."),
        ("Resilience Through Adversity",
         "Over 6 months of bear market, the community absorbed 50-70% portfolio drawdowns, multiple coin "
         "delistings, and persistent manipulation frustration -- yet members kept coming back, supporting each "
         "other, and sharing knowledge. The coping mechanism is humor and mutual support."),
        ("Peer Learning & Community Bonding",
         "Members help strangers with chart reading, platform navigation, and trade setups at 2-3 AM. The desire "
         "for IRL meetups (Delhi Feb 22), members offering to meet at branches, and late-night exam-while-trading "
         "conversations create genuine social cohesion beyond just trading."),
        ("Gamification & Rewards",
         "Quizzes with Rs 20,000 token reward pools, #TradeAndWin10L campaigns, PnL flexing with WhatsApp sharing, "
         "and poll-based engagement keep casual users active while educating them on new tokens."),
    ]
    for title, desc in pillars:
        story.append(Paragraph(f"<b>{title}</b>", styles['SmallBold']))
        story.append(Paragraph(desc, styles['Body']))

    story.append(PageBreak())

    # ========== SECTION 8: WHAT WORKS ==========
    story.append(Paragraph("8. What Works: Proven Engagement Mechanics", styles['SectionHead']))
    story.append(HRFlowable(width="100%", thickness=1, color=HexColor('#e94560'), spaceAfter=12))

    works_data = [
        ['Mechanic', 'Channel', 'Evidence (6 months)'],
        ['Structured trade signals (Entry/SL/TP)', 'Trade Signals', '1,007 msgs, 71% want high-risk setups, EPIC TP1 hit'],
        ['Daily DEX alpha reports', 'Web3', 'Professional format daily: launchpad + tokens + market health'],
        ['Quiz-based token education', 'Quiz, Web3 Quiz', '3,124 msgs, Rs 20K pools, detailed user answers in Hindi'],
        ['PnL screenshot sharing', 'Flex your PnL', '18,181 msgs, WhatsApp share for virality, emoji celebrations'],
        ['Hindi-first communication', 'All channels', '60%+ conversations Hindi, lowers barrier for Indian retail'],
        ['Admin responsiveness (The0xGoku)', 'Trader Lounge', 'Active 2-3 AM, personal trading, exam banter, signal delivery'],
        ['Educational polls', 'Announcements', '329 votes on charts vs copy trades, anonymous polling'],
        ['Zero-fee product launches', 'Announcements', 'Crypto Options Rs 0 fees -- permanent, not promotional'],
        ['Anti-scam infrastructure', 'Scam Alert', 'Clear rules, 2FA push, look-alike warnings, block protocol'],
        ['IRL meetup interest', 'Trader Lounge', 'Delhi meetup pinned, members asking to meet at branches'],
        ['Late-night community culture', 'Trader Lounge', 'Substantive conversations 10PM-3AM, creates belonging'],
        ['Humor and Bollywood references', 'Trader Lounge', 'Coping mechanism through bear market, retains members'],
    ]
    works_table = Table(works_data, colWidths=[1.8*inch, 1.2*inch, 3.0*inch])
    works_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), HexColor('#0f3460')),
        ('TEXTCOLOR', (0, 0), (-1, 0), white),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 7.5),
        ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 1), (-1, -1), 7),
        ('GRID', (0, 0), (-1, -1), 0.5, HexColor('#cccccc')),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [white, HexColor('#f8f8f8')]),
        ('TOPPADDING', (0, 0), (-1, -1), 3),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
        ('LEFTPADDING', (0, 0), (-1, -1), 5),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
    ]))
    story.append(works_table)

    story.append(PageBreak())

    # ========== SECTION 9: GAPS ==========
    story.append(Paragraph("9. What Doesn't Work: Gaps & Failures", styles['SectionHead']))
    story.append(HRFlowable(width="100%", thickness=1, color=HexColor('#e94560'), spaceAfter=12))

    gaps_data = [
        ['Gap', 'Severity', 'Duration', 'Impact'],
        ['Spot SL tool missing', 'HIGH', '6+ months unfixed', 'Users losing money, can\'t protect spot positions'],
        ['Onboarding funnel empty', 'HIGH', 'Since launch', 'Getting Started has 2 messages; no beginner path'],
        ['Quiz program dormant', 'HIGH', '2+ months', 'Proven engagement driver left to die; members asking for it'],
        ['WAGMI Wisdom inconsistent', 'MEDIUM', '6+ months', 'Months-long content gaps; strong when active'],
        ['Web3 token selling stuck', 'HIGH', 'Ongoing', 'Users stuck 3+ days; liquidity/rug pull damage to trust'],
        ['Feature requests ignored', 'HIGH', '6+ months', 'Liquidation alerts, AI insights, 3-min charts -- none shipped'],
        ['CoinDCX Blogs underutilized', 'MEDIUM', 'Since launch', 'Only 3 messages; massive distribution wasted'],
        ['Fee perception problem', 'MEDIUM', 'Dec 2025+', 'Users comparing to competitors; retention risk'],
        ['No structured mentorship', 'MEDIUM', 'Since launch', 'Peer help is organic but no "ask a pro" system'],
        ['Beginner/advanced mixing', 'LOW', 'Web3 channel', 'Advanced alpha next to "how to activate options"'],
    ]
    gaps_table = Table(gaps_data, colWidths=[1.5*inch, 0.7*inch, 1.0*inch, 2.8*inch])
    gaps_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), HexColor('#0f3460')),
        ('TEXTCOLOR', (0, 0), (-1, 0), white),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 7.5),
        ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 1), (-1, -1), 7),
        ('GRID', (0, 0), (-1, -1), 0.5, HexColor('#cccccc')),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [white, HexColor('#f8f8f8')]),
        ('TOPPADDING', (0, 0), (-1, -1), 3),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
        ('LEFTPADDING', (0, 0), (-1, -1), 5),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
    ]))
    story.append(gaps_table)

    story.append(PageBreak())

    # ========== SECTION 10: RECOMMENDATIONS ==========
    story.append(Paragraph("10. Strategic Recommendations", styles['SectionHead']))
    story.append(HRFlowable(width="100%", thickness=1, color=HexColor('#e94560'), spaceAfter=12))

    story.append(Paragraph("Tier 1 -- High Impact, Immediate (backed by 6 months of user demand)", styles['SubHead']))
    tier1 = [
        "<b>1. Ship the Spot Stop-Loss Tool:</b> Requested since September 2025. Users have lost money because this doesn't exist. The admin himself said 'already informed the team.' 6 months later, still missing. This is the #1 product trust issue.",
        "<b>2. Advance Liquidation Alert System:</b> Push notifications at 50%, 75%, 90% margin thresholds -- not just post-liquidation. User explicitly described this feature request with clear UX in February.",
        "<b>3. Revive the Quiz Program IMMEDIATELY:</b> Both Quiz channels dormant since January. This was the single most effective engagement + education tool. Restart with weekly cadence, new token partnerships, higher rewards.",
        "<b>4. AI Market Intelligence Bot:</b> Community explicitly asked for AI-powered insights. Competitor exchanges already have this ('other exchange app AI ko already inbuilt kr chuke h coindcx piche h thoda'). Critical competitive gap.",
    ]
    for t in tier1:
        story.append(Paragraph(t, styles['BulletCustom']))

    story.append(Spacer(1, 10))

    story.append(Paragraph("Tier 2 -- Medium Impact, Strategic", styles['SubHead']))
    tier2 = [
        "<b>5. Getting Started Overhaul:</b> Build a structured 7-day onboarding: KYC > First trade > Understanding charts > Futures basics > Web3 intro > Quiz participation > Join Trader Lounge. Currently has just 2 messages.",
        "<b>6. Web3 Token Liquidity Checker:</b> Before users buy, show liquidity depth and rug-pull risk score. Addresses the #1 Web3 pain point (unable to sell tokens for days).",
        "<b>7. Regional Meetup Program:</b> Delhi interest proven (Feb 22 meetup). Expand to Mumbai, Bangalore, Hyderabad. The community craves IRL connection.",
        "<b>8. Fee Transparency Campaign:</b> Users comparing to competitors. Address this proactively with fee comparison content and value-add narrative.",
        "<b>9. WAGMI Wisdom Editorial Calendar:</b> Strong content but months-long gaps. Commit to weekly posts -- Futures vs Spot, weekly analysis, project deep-dives.",
    ]
    for t in tier2:
        story.append(Paragraph(t, styles['BulletCustom']))

    story.append(Spacer(1, 10))

    story.append(Paragraph("Tier 3 -- Growth & Expansion", styles['SubHead']))
    tier3 = [
        "<b>10. Trader Spotlight Program:</b> Feature top community traders weekly from Flex your PnL. Interview their strategy, share in WAGMI Wisdom.",
        "<b>11. Copy Trading Integration:</b> Let users auto-follow The0xGoku's signals on CoinDCX. Bridge the gap between signal posting and execution.",
        "<b>12. Hindi Crypto Education Series:</b> Video/text content covering TA basics, futures risk management, Web3 safety. Post consistently in WAGMI Wisdom.",
        "<b>13. Memecoin Alpha Leaderboard:</b> Gamify who calls the best Web3 plays. Track community predictions vs outcomes. Monthly rewards.",
        "<b>14. CoinDCX Blogs Revival:</b> Only 3 messages -- daily blog summaries, infographic cards, blog-to-quiz pipeline.",
    ]
    for t in tier3:
        story.append(Paragraph(t, styles['BulletCustom']))

    story.append(PageBreak())

    # ========== SECTION 11: RISK SIGNALS ==========
    story.append(Paragraph("11. Risk Signals", styles['SectionHead']))
    story.append(HRFlowable(width="100%", thickness=1, color=HexColor('#e94560'), spaceAfter=12))

    risk_data = [
        ['Risk', 'Severity', 'Evidence (from 6-month data)', 'Mitigation'],
        ['Rug pull exposure eroding trust', 'CRITICAL', 'Users stuck selling Web3 tokens for 3+ days; multiple reports', 'Liquidity checker, mandatory warnings pre-purchase'],
        ['Feature request fatigue', 'HIGH', 'Spot SL, liquidation alerts asked for 6+ months; none shipped', 'Ship at least 1 major request per quarter'],
        ['Competitor curiosity', 'HIGH', 'Users asking "any other good crypto platform?"', 'Fee transparency, feature parity, value-add narrative'],
        ['Scam DMs targeting members', 'HIGH', 'Dedicated Scam Alert channel; increase in attempts noted', '2FA push, auto-block bots, verification badges'],
        ['Quiz engagement decay', 'MEDIUM', 'Both channels dormant 2+ months despite proven high engagement', 'Restart immediately with fresh format'],
        ['Coin delisting financial damage', 'MEDIUM', 'Rs 23,724 loss, Rs 5L+ total losses; emotional trust damage', 'Advance delisting warnings, grace period for exit'],
        ['Admin single point of failure', 'MEDIUM', 'The0xGoku is the primary engagement driver; if he leaves...', 'Diversify admin roster, community moderator program'],
        ['Content consistency gaps', 'LOW', 'WAGMI Wisdom has months-long posting gaps', 'Editorial calendar, dedicated content team'],
    ]
    risk_table = Table(risk_data, colWidths=[1.2*inch, 0.6*inch, 2.2*inch, 2.0*inch])
    risk_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), HexColor('#8b0000')),
        ('TEXTCOLOR', (0, 0), (-1, 0), white),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 7),
        ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 1), (-1, -1), 6.5),
        ('GRID', (0, 0), (-1, -1), 0.5, HexColor('#cccccc')),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [white, HexColor('#fff5f5')]),
        ('TOPPADDING', (0, 0), (-1, -1), 3),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
        ('LEFTPADDING', (0, 0), (-1, -1), 4),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
    ]))
    story.append(risk_table)

    story.append(PageBreak())

    # ========== SECTION 12: FINAL VERDICT ==========
    story.append(Paragraph("12. Competitive Positioning & Final Verdict", styles['SectionHead']))
    story.append(HRFlowable(width="100%", thickness=1, color=HexColor('#e94560'), spaceAfter=12))

    story.append(Paragraph("What CoinDCX Community Does Better Than Most", styles['SubHead']))
    better = [
        "Hindi-first approach creates a defensive moat in Indian retail crypto",
        "Integrated quiz-to-token-discovery pipeline is unique in the Indian exchange landscape",
        "Active admin engagement (not just broadcast channels) -- The0xGoku is a community asset",
        "PnL sharing with built-in virality (#TradeAndWin10L + WhatsApp share buttons)",
        "Free trade signals from in-house analyst with direct futures execution links",
        "Zero-fee crypto options -- permanent, not promotional",
        "INR-based US Stock Futures -- expanding beyond crypto",
    ]
    for b in better:
        story.append(Paragraph(f"- {b}", styles['BulletCustom']))

    story.append(Spacer(1, 10))

    story.append(Paragraph("Where It Falls Short", styles['SubHead']))
    short = [
        "Feature requests go unaddressed for 6+ months -- erodes trust in product team",
        "No structured mentorship or learning paths -- Getting Started is almost empty",
        "Web3 onboarding is rough -- users getting stuck selling tokens with no resolution",
        "Content cadence is inconsistent -- WAGMI Wisdom has months-long gaps",
        "Quiz program has gone dormant despite being the most effective engagement tool",
        "Fee perception problem emerging -- users exploring competitors",
        "Single admin dependency (The0xGoku) is a retention risk",
    ]
    for s in short:
        story.append(Paragraph(f"- {s}", styles['BulletCustom']))

    story.append(Spacer(1, 20))

    # Final verdict box
    verdict_data = [[Paragraph(
        '<b>BOTTOM LINE</b><br/><br/>'
        'The CoinDCX Telegram community is a <b>Hindi-first, trader-centric, gamification-driven</b> ecosystem '
        'with genuine social bonds, active admin engagement, and a unique quiz-based token education model. '
        'The community has survived a brutal 6-month bear market through humor, peer support, and the magnetic '
        'presence of The0xGoku.<br/><br/>'
        'The community stands for <b>DYOR culture, peer learning, trader empowerment, and safety-first crypto '
        'adoption in India.</b><br/><br/>'
        'The biggest opportunities lie in: <b>(1)</b> Shipping the Spot SL tool and liquidation alerts that have '
        'been requested for 6 months, <b>(2)</b> Reviving the dormant quiz engine, <b>(3)</b> Building AI-powered '
        'market tools the community explicitly asked for, and <b>(4)</b> Creating a proper onboarding funnel from '
        'beginner to confident trader.<br/><br/>'
        'The foundation is strong. The community is loyal. But loyalty without product responsiveness has a shelf life. '
        'The window to act on these insights is now.',
        ParagraphStyle('verdict_text', fontSize=9.5, leading=14, fontName='Helvetica', textColor=HexColor('#1a1a2e'))
    )]]
    verdict_table = Table(verdict_data, colWidths=[5.8*inch])
    verdict_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), HexColor('#f0f4ff')),
        ('BORDER', (0, 0), (-1, -1), 2, HexColor('#0f3460')),
        ('BOX', (0, 0), (-1, -1), 2, HexColor('#0f3460')),
        ('TOPPADDING', (0, 0), (-1, -1), 16),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 16),
        ('LEFTPADDING', (0, 0), (-1, -1), 16),
        ('RIGHTPADDING', (0, 0), (-1, -1), 16),
    ]))
    story.append(verdict_table)

    # Build
    doc.build(story)
    print("PDF generated successfully!")

if __name__ == "__main__":
    build_report()
