# LF-07 v2 (4 Dec): retention rewrite + Shorts-template visuals.
# L rows: (act, beat, show, say_or_None, gap, vis). Act 0 = cold open.
# show: *word* = yellow highlight. say: TTS text when it differs (years spelled out etc.).
# vis: what the right-hand stage shows from this line; None = keep the previous stage.
#   ("logo", key)                       one big sticker (crest or league logo)
#   ("big", text, sub, color)           giant number card
#   ("count", a, b, fmt, sub)           counter that races a -> b (fmt like "£{:,}M" / "£{:.1f}BN")
#   ("bars", [(label, value, colour, crest|None, valtext)], unit_note)
#   ("stamp", text, colour, crest|None) slammed stamp (crest underneath if given)
#   ("crests", [keys])                  stickers slapped one per named word
#   ("photo", key, crest, caption)      round photo badge + crest
#   ("pyramid", n, hi, note)            league pyramid, n tiers, hi = tiers lit
#   ("split",)                          top tier breaks away from the pyramid
#   ("quote", text, who)                quote card
#   ("chips", [text...])                stacked label chips
#   ("chapter", num, title)             full-screen chapter card
#   ("mystery", key)                    crest blacked out with a "?"
#   ("reveal", key)                     the blacked-out crest revealed
#   ("verdict", yes_no, colour, text)   verdict stamp
#   ("next", text)                      end card: watch next
KICK = {0: "FOLLOW THE MONEY", 1: "CH.1 · THE BREAKAWAY", 2: "CH.2 · THE CLIFF", 3: "CH.3 · WHO STOPS IT?"}
L = [
# ---------------- COLD OPEN (payoff in the first 10 s, open loop on the mystery club)
(0,"c_hook","In *1992*, the Premier League's first TV deal was worth about *£304 million*.","In nineteen ninety-two, the Premier League's first TV deal was worth about three hundred and four million pounds.",0.25,("count",0,304,"£{:,}M","1992 · FIRST LIVE TV DEAL")),
(0,"c_hook","Today, the UK deal alone is worth *£6.7 billion*.","Today, the UK deal alone is worth six point seven billion pounds.",0.25,("count",0.3,6.7,"£{:.1f}BN","2025-29 · UK RIGHTS")),
(0,"c_hook","And the rest of the world now pays even *more* than Britain does.",None,0.35,("bars",[("UK",5.1,"#2b6cb0",None,"£5.1BN"),("OVERSEAS",5.3,"#F2C200",None,"£5.3BN")],"TV RIGHTS 2022-25")),
(0,"c_book","So the clubs must be rolling in it. Last season they earned a record *£6.8 billion*...","So the clubs must be rolling in it. Last season they earned a record six point eight billion pounds.",0.2,("logo","pl")),
(0,"c_book","...and still lost *£948 million* between them.","And still lost nine hundred and forty-eight million between them.",0.4,("stamp","-£948M","#D7261E",None)),
(0,"c_down","One division down, the Championship lost another *£355 million*.","One division down, the Championship lost another three hundred and fifty-five million.",0.3,("stamp","-£355M","#D7261E","efl")),
(0,"c_down","And one club didn't just lose money. It lost its place in the league.",None,0.35,("mystery","bury")),
(0,"c_title","Stay to the end: you'll see which club, who's stepping in to stop it, and our verdict.",None,0.3,("chips",["WHICH CLUB?","WHO STOPS IT?","OUR VERDICT"])),
(0,"c_title","Is the Premier League's money *breaking* football?",None,0.9,("chapter","","IS THE PREMIER LEAGUE'S MONEY BREAKING FOOTBALL?")),
# ---------------- ACT 1: THE BREAKAWAY
(1,"a1card","Chapter one. *The breakaway.*",None,0.5,("chapter","1","THE BREAKAWAY")),
(1,"a1split","Before *1992*, England's top division was part of the Football League. TV money was shared down all *four* divisions.","Before nineteen ninety-two, England's top division was part of the Football League. TV money was shared down all four divisions.",0.3,("pyramid",4,[0,1,2,3],"FOOTBALL LEAGUE · 92 CLUBS")),
(1,"a1split","Then five clubs started pushing for a bigger slice.",None,0.2,("crests",["manutd","liverpool","arsenal","everton","spurs"])),
(1,"a1split","Manchester United, Liverpool, Arsenal, Everton and Tottenham. The so-called *Big Five*.",None,0.3,None),
(1,"a1split","The plan: break away, and keep the TV money for the top division *only*.",None,0.3,("split",)),
(1,"a1split","In *1992*, the First Division clubs resigned, and the Premier League was born.","In nineteen ninety-two, the First Division clubs resigned, and the Premier League was born.",0.4,("logo","pl")),
(1,"a1sky","Its first live TV deal went to a young satellite broadcaster: Sky. About *£304 million* over five seasons, with BBC highlights on top.","Its first live TV deal went to a young satellite broadcaster: Sky. About three hundred and four million pounds over five seasons, with B B C highlights on top.",0.35,("count",0,304,"£{:,}M","SKY + BBC · 5 SEASONS")),
(1,"a1deane","On the *15th of August 1992*, Brian Deane scored the Premier League's first ever goal. Sheffield United, against Manchester United.","On the fifteenth of August nineteen ninety-two, Brian Deane scored the Premier League's first ever goal. Sheffield United, against Manchester United.",0.3,("photo","deane","sheffutd","BRIAN DEANE · 15.08.1992")),
(1,"a1deane","Nobody watching knew what that league was about to become.",None,0.45,None),
(1,"a1grow","Every few years, the price went up. The current UK deal, *2025* to *2029*, is worth *£6.7 billion*.","Every few years, the price went up. The current UK deal, twenty twenty-five to twenty twenty-nine, is worth six point seven billion pounds.",0.3,("bars",[("1992",0.304,"#2b6cb0",None,"£304M"),("2025-29",6.7,"#F2C200",None,"£6.7BN")],"UK TV RIGHTS")),
(1,"a1grow","Sky and TNT Sports show the live games, the BBC the highlights. The league called it the biggest sports rights deal ever done in the UK.","Sky and T N T Sports show the live games, the B B C the highlights. The league called it the biggest sports rights deal ever done in the UK.",0.4,("chips",["SKY · LIVE","TNT SPORTS · LIVE","BBC · HIGHLIGHTS"])),
(1,"a1world","Then something happened that nobody in 1992 saw coming.","Then something happened that nobody in nineteen ninety-two saw coming.",0.3,("stamp","PLOT TWIST","#F2C200",None)),
(1,"a1world","For *2022* to *2025*, overseas rights were worth about *£5.3 billion*. The UK deal: *£5.1 billion*.","For twenty twenty-two to twenty twenty-five, overseas rights were worth about five point three billion pounds. The UK deal: five point one billion.",0.3,("bars",[("UK",5.1,"#2b6cb0",None,"£5.1BN"),("OVERSEAS",5.3,"#F2C200",None,"£5.3BN")],"TV RIGHTS 2022-25")),
(1,"a1world","For the first time, the world paid more for the Premier League than Britain did.",None,0.45,("stamp","WORLD > UK","#F2C200","pl")),
(1,"a1spend","And the clubs spend it. In *2024/25*, wages hit a record *£4.4 billion*. *65p* of every pound they earned.","And the clubs spend it. In twenty twenty-four twenty-five, wages hit a record four point four billion pounds. Sixty-five pence of every pound they earned.",0.3,("bars",[("REVENUE",6.8,"#2b6cb0",None,"£6.8BN"),("WAGES",4.4,"#F2C200",None,"£4.4BN")],"PREMIER LEAGUE 2024/25 · DELOITTE")),
(1,"a1spend","Add transfers, and clubs that earned *£6.8 billion* still lost *£948 million* before tax.","Add transfers, and clubs that earned six point eight billion pounds still lost nine hundred and forty-eight million before tax.",0.35,("stamp","-£948M","#D7261E","pl")),
(1,"a1hook","But that's not the scary number. The scary number is one division down.",None,0.8,("logo","efl")),
# ---------------- ACT 2: THE CLIFF
(2,"a2card","Chapter two. *The cliff.*",None,0.5,("chapter","2","THE CLIFF")),
(2,"a2rev","In *2024/25*, all twenty-four Championship clubs together earned *£942 million*.","In twenty twenty-four twenty-five, all twenty-four Championship clubs together earned nine hundred and forty-two million pounds.",0.3,("count",0,942,"£{:,}M","CHAMPIONSHIP · 24 CLUBS")),
(2,"a2rev","The Premier League earned more than *seven times* that.",None,0.3,("bars",[("PREMIER LEAGUE",6.8,"#2b6cb0","pl","£6.8BN"),("CHAMPIONSHIP",0.942,"#F2C200","efl","£942M")],"REVENUE 2024/25 · DELOITTE")),
(2,"a2rev","And Championship clubs lost *£355 million* before tax.","And Championship clubs lost three hundred and fifty-five million pounds before tax.",0.4,("stamp","-£355M","#D7261E","efl")),
(2,"a2why","So why spend money you don't have? Because the prize for promotion is so big.",None,0.3,("logo","pl")),
(2,"a2why","Deloitte, who study these numbers every year, say the threat of sanctions, or even collapse, isn't enough to stop clubs spending beyond their means.",None,0.3,("quote","The threat of sanctions, or even collapse, isn't enough to stop clubs spending beyond their means.","DELOITTE, PARAPHRASED")),
(2,"a2why","The lure of the Premier League is *stronger*.",None,0.45,None),
(2,"a2para","Then there are parachute payments.",None,0.25,("stamp","PARACHUTE","#F2C200",None)),
(2,"a2para","A club relegated from the Premier League gets *55%* of a full equal share in its first season down. That's been worth more than *£40 million*.","A club relegated from the Premier League gets fifty-five percent of a full equal share in its first season down. That's been worth more than forty million pounds.",0.3,("count",0,40,"£{:,}M+","PARACHUTE · YEAR ONE")),
(2,"a2para","A Championship club without one gets a solidarity payment worth a *fraction* of that.",None,0.3,("bars",[("PARACHUTE",40,"#F2C200",None,"£40M+"),("SOLIDARITY",5.5,"#2b6cb0",None,"A FRACTION")],"PER CLUB · ONE SEASON")),
(2,"a2para","So the league below is split in two: clubs with parachutes, and everyone chasing them.",None,0.45,None),
(2,"a2bury","Remember the club that lost its place in the league? This is it.",None,0.3,("reveal","bury")),
(2,"a2bury","On the *27th of August 2019*, Bury were expelled from the Football League, after more than a century as members.","On the twenty-seventh of August twenty nineteen, Berry were expelled from the Football League, after more than a century as members.",0.3,("stamp","EXPELLED","#D7261E","bury")),
(2,"a2bury","They were the first club to lose their league place in *27 years*.","They were the first club to lose their league place in twenty-seven years.",0.3,("big","27","YEARS SINCE THE LAST ONE","#F2C200")),
(2,"a2bury","Bury were never a Premier League club. But they lived in the same system, where spending to climb looks like the only plan.","Berry were never a Premier League club. But they lived in the same system, where spending to climb looks like the only plan.",0.4,("pyramid",4,[0],"ONE SYSTEM · ONE PRIZE")),
(2,"a2hook","So who is supposed to stop this? For years, the answer was: the clubs themselves.",None,0.8,("stamp","WHO?","#F2C200",None)),
# ---------------- ACT 3: WHO STOPS IT?
(3,"a3card","Chapter three. *Who stops it?*",None,0.5,("chapter","3","WHO STOPS IT?")),
(3,"a3rules","The Premier League does have spending rules. And they bite.",None,0.3,("logo","pl")),
(3,"a3rules","In *2023/24*, Everton were deducted points twice. *Eight* in total.","In twenty twenty-three twenty-four, Everton were deducted points twice. Eight in total.",0.25,("stamp","-8 PTS","#D7261E","everton")),
(3,"a3rules","Nottingham Forest were deducted *four*.",None,0.3,("stamp","-4 PTS","#D7261E","forest")),
(3,"a3rules","But rules written by the clubs only go so far.",None,0.45,None),
(3,"a3law","So the government stepped in. The Football Governance Act became law on the *21st of July 2025*.","So the government stepped in. The Football Governance Act became law on the twenty-first of July twenty twenty-five.",0.3,("big","21.07.2025","FOOTBALL GOVERNANCE ACT","#F2C200")),
(3,"a3law","It created an Independent Football Regulator, covering the top *five* tiers of English football.",None,0.3,("pyramid",5,[0,1,2,3,4],"REGULATED · TOP 5 TIERS")),
(3,"a3law","Its job: protect the financial health of clubs, and their heritage.",None,0.5,("chips",["FINANCIAL HEALTH","CLUB HERITAGE"])),
(3,"a3verdict","So, is the Premier League's money breaking football? Here's our verdict.",None,0.4,("chapter","","OUR VERDICT")),
(3,"a3verdict","At the top: *no*. The Premier League has never been richer, or more wanted around the world.",None,0.3,("verdict","NO","#2f9e5b","THE TOP")),
(3,"a3verdict","Underneath: *yes*. The gap is so big that clubs gamble to cross it. And some, like Bury, don't survive the bet.","Underneath: yes. The gap is so big that clubs gamble to cross it. And some, like Berry, don't survive the bet.",0.35,("verdict","YES","#D7261E","UNDERNEATH")),
(3,"a3verdict","The money isn't breaking the top of the pyramid. It's *stretching* everything underneath.",None,0.6,("pyramid",5,[0],"STRETCHED")),
(3,"a3cta","Your turn. Should the Premier League share more of its money with the clubs below? *Yes* or *no*, in the comments.",None,0.35,("chips",["SHARE MORE?","YES / NO · COMMENTS"])),
(3,"a3cta","And to see how one court case changed every footballer's contract, watch our Bosman story next.",None,1.0,("next","THE BOSMAN RULING")),
]
